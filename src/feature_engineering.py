# src/feature_engineering.py

# GPS Player KPI Analysis — Feature Engineering

# -----------------------------------------------

# Author : Flaviu Pop
# Course : Data Analytics in Sport | Johan Cruyff Institute | November 2025

# Description:
#   Reads raw GPS match data (gps_raw.csv) and engineers the following features:
#     - Formatted datetime (parsed and sorted)
#     - Speed in m/s
#     - Instantaneous acceleration in m/s²
#     - Sprint flag       : 1 when speed crosses the 25 km/h threshold
#     - Acceleration flags: 1 at local peak acceleration ≥ 3 or ≥ 4 m/s², respectively
#     - Deceleration flags: 1 at local peak deceleration ≤ -3 or ≤ -4 m/s², respectively

# Input  : gps_raw.csv
# Output : gps_processed.csv

# Usage  : python feature_engineering.py

import pandas as pd
import numpy as np
from pathlib import Path


BASE_DIR = Path(__file__).parent.parent
DATA_DIR = BASE_DIR / "data"

INPUT_CSV  = DATA_DIR / "gps_raw.csv"
OUTPUT_CSV = DATA_DIR / "gps_processed.csv"

print("\nInput Path File: " + str(INPUT_CSV))
print("\nOutput Path File: " + str(OUTPUT_CSV))


def peak_flag(series: pd.Series, threshold: float, direction: str = 'acc') -> pd.Series:
    """
    Detect local peaks (for acceleration) or local troughs (for deceleration).

    Parameters
    ----------
    series    : acceleration series (m/s²)
    threshold : absolute threshold value (positive number)
    direction : 'acc' for acceleration peaks, 'dec' for deceleration troughs
    """
    if direction == 'acc':
        condition = (
                (series >= threshold) &
                (series > series.shift(1)) &
                (series >= series.shift(-1))
        )
    else:  # deceleration (negative values)
        condition = (
                (series <= -threshold) &
                (series < series.shift(1)) &
                (series <= series.shift(-1))
        )

    return condition.fillna(False).astype(int)


# === 1. Load Data =====================================================================================================

df = pd.read_csv(INPUT_CSV)
print(f"Loaded: {len(df):,} rows × {df.shape[1]} columns")


# === 2. Parse and Sort by Timestamp ===================================================================================
# Format: 20181031T202537300 (YYYYMMDDTHHMMSSmmm)

df['Formatted_DateTime'] = pd.to_datetime(
    df['time[ISO-UTC]'], format='%Y%m%dT%H%M%S%f'
)
df = df.sort_values('Formatted_DateTime').reset_index(drop=True)


# === 3. Time Differences (seconds between consecutive rows) ===========================================================

df['time_delta_s'] = (
    df['Formatted_DateTime'] - df['Formatted_DateTime'].shift(1)
).dt.total_seconds()

time_diffs_seconds = df['time_delta_s'].values


# === 4. Speed Conversion: km/h → m/s ==================================================================================

df['speed_m_s'] = df['speed[km/h]'] * 1000 / 3600


# ── 5. Instantaneous Acceleration (m/s²) ─────────────────────────────────────
# a = Δv / Δt

df['acceleration_m_s2'] = (
    df['speed_m_s'] - df['speed_m_s'].shift(1)
) / time_diffs_seconds


# Handle edge cases: infinite values and NaN → 0
df['acceleration_m_s2'] = (
    df['acceleration_m_s2']
    .replace([np.inf, -np.inf], np.nan)
    .fillna(0)
)


# === 6. Sprint Flag ===================================================================================================
# Flag = 1 at the moment speed crosses above the 25 km/h threshold
# (rising edge detection: current ≥ 25 AND previous < 25)

df['speed_flag'] = (
    (df['speed[km/h]'] >= 25) &
    (df['speed[km/h]'].shift(1) < 25)
).astype(int)


# === 7. Acceleration Flags ============================================================================================
# Flag = 1 at a local peak acceleration above the threshold
# Local peak: current value > previous AND current value ≥ next
# Similar for deceleration, but to take into account deceleration definition

df['acc_flag_3'] = peak_flag(df['acceleration_m_s2'], threshold=3, direction='acc')
df['acc_flag_4'] = peak_flag(df['acceleration_m_s2'], threshold=4, direction='acc')
df['dec_flag_3'] = peak_flag(df['acceleration_m_s2'], threshold=3, direction='dec')
df['dec_flag_4'] = peak_flag(df['acceleration_m_s2'], threshold=4, direction='dec')


# === 8. Summary =======================================================================================================

print("\n── Feature Engineering Summary ──────────────────────────────")
print(f"  Sprints (speed ≥ 25 km/h)       : {df['speed_flag'].sum():>6}")
print(f"  Accelerations ≥ 3 m/s²          : {df['acc_flag_3'].sum():>6}")
print(f"  Accelerations ≥ 4 m/s²          : {df['acc_flag_4'].sum():>6}")
print(f"  Decelerations ≥ 3 m/s²          : {df['dec_flag_3'].sum():>6}")
print(f"  Decelerations ≥ 4 m/s²          : {df['dec_flag_4'].sum():>6}")
print(f"  Acceleration range              : "
      f"{df['acceleration_m_s2'].min():.2f} to "
      f"{df['acceleration_m_s2'].max():.2f} m/s²")
print("─────────────────────────────────────────────────────────────")


# === 9. Save Output ===================================================================================================

df.to_csv(OUTPUT_CSV, index=False)

print(f"\nSaved → {OUTPUT_CSV}")
print(f"Shape  : {df.shape[0]:,} rows × {df.shape[1]} columns")
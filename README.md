# GPS Player KPI Analysis
### Single-Match Performance Analysis from GPS Data | Python · Tableau

**Author:** Flaviu Pop  
**Tools:** Python (Pandas, NumPy) · Tableau · PowerPoint  
**Institution:** Johan Cruyff Institute  
**Course:** Data Analytics in Sport (November 2025)  
**Data:** GPS football match data — Team A vs Team B (Switzerland, 31-10-2018)

---

## Project Overview

This project performs a complete **physical performance analysis** of a single
outfield player (Player X) during a 90-minute football match, using raw GPS data
recorded at 0.1-second intervals (59,332 rows).

The analysis covers Heart Rate, Distance, Speed, and Accelerations/Decelerations,
comparing measured values against published benchmarks for professional outfield players.

---

## Key Findings

| KPI | Player X | Benchmark         | Status |
|---|---|-------------------|---|
| Distance | 9.24 km | 11.00 km / 90 min | ⚠️ Below benchmark |
| High Intensity Distance | 0.00 km | 1.00 km / 90 min  | 🔴 Critical |
| Average Speed | 5.0 km/h | 8 km/h            | 🔴 Critical |
| Sprints (>25 km/h) | 2 | ~20 / 90 min      | 🔴 Critical |
| Accelerations >3 m/s² | 35 | ~40 / 90 min      | ⚠️ Below benchmark |
| Decelerations >3 m/s² | 92 | ~50 / 90 min      | ⚠️ Atypical |
| HR Average | 118 bpm | Context-dependent | ⚠️ Abnormal pattern |

**Overall conclusion:** Multiple critical indicators suggest the player was almost
entirely inactive during the match. The dramatic performance drop between the first
and second half, combined with zero High Intensity Distance and abnormal HR patterns,
requires immediate medical investigation.

---

## Repository Structure

```
gps-player-kpi-analysis/
│
├── README.md                          ← This file
│
├── data/
│   ├── gps_02.csv                     ← Raw GPS data (59,332 rows × 0.1s intervals)
│   └── gps_02_acc_speeds_no.csv       ← Processed data with engineered features
│
├── src/
│   └── feature_engineering.py         ← Python script: feature computation
│
├── presentation/
│   ├── GPS_Player_Analysis.pdf        ← Final analysis report (PDF)
│   └── GPS_Player_Analysis.pptx       ← Original PowerPoint presentation
│
└── tableau/
    ├── GPS_KPIs Player_Analysis.twbx  ← Packaged workbook — includes dashboard and data
    └── README_tableau.md              ← Tableau Public dashboard link & notes
```

---

## Data Description

### Raw Data (`gps_02.csv`)

| Column           | Description                                          |
|------------------|------------------------------------------------------|
| `time[ISO-UTC]`  | Timestamp in ISO format (recorded every 0.1 seconds) |
| `xPos[m]`        | Horizontal coordinate on the pitch in meters         |
| `yPos[m]`        | Vertical coordinate on the pitch in meters           |
| `Latitude[deg]`  | GPS latitude coordinate                              |
| `Longitude[deg]` | GPS longitude coordinate                             |
| `speed[km/h]`    | Player speed in km/h                                 |
| `hr[bpm]`        | Heart rate in beats per minute                       |

### Processed Data (`gps_02_acc_speeds_no.csv`)
All original columns plus:

| Column               | Type | Description                                           |
|----------------------|---|-------------------------------------------------------|
| `Formatted_DateTime` | datetime | Parsed and sorted timestamp                           |
| `Speed_mps` | float | Speed converted to m/s                                |
| `Acceleration_m_s2` | float | Instantaneous acceleration in m/s²                    |
| `speeds`             | int (0/1) | Sprint flag: 1 when speed crosses ≥ 25 km/h threshold |
| `acc3`               | int (0/1) | Peak acceleration flag: local maximum ≥ 3 m/s²        |
| `acc4`               | int (0/1) | Peak acceleration flag: local maximum ≥ 4 m/s²        |
| `dec3`               | int (0/1) | Peak deceleration flag: local minimum ≤ -3 m/s²       |
| `dec4`               | int (0/1) | Peak deceleration flag: local minimum ≤ -4 m/s²       |

---

## Methodology

### 1. Data Preparation (Python)
- Parsed ISO timestamp → `Formatted_DateTime`
- Computed time differences between consecutive rows (0.1s intervals)
- Converted speed from km/h to m/s

### 2. Feature Engineering (Python)
- **Acceleration:** `Δspeed / Δtime` using consecutive row differences
- **Sprint flags:** Binary flag triggered when speed crosses the 25 km/h threshold
- **Acceleration/Deceleration flags:** Local peak detection — flagged when the value
  exceeds the threshold AND is a local maximum/minimum (higher/lower than adjacent values), respectively.
- Handled edge cases: infinite values replaced with NaN, then filled with 0

### 3. Visualization & Analysis (Tableau)
- HR zones distribution and time-series correlation with distance and intensity metrics
- Speed zone distribution and per-half comparison
- First-half vs second-half KPI comparison across all metrics
- Pitch coverage maps using GPS latitude/longitude coordinates

### 4. Benchmark Comparison
Reference values sourced from published sports science literature:
- Distance: 11.00 km per 90 minutes
- High Intensity Distance (>30 km/h): 1.00 km per 90 minutes
- Sprints (>25 km/h): ~20 per 90 minutes
- Accelerations >3 m/s²: ~40 per 90 minutes
- Decelerations >3 m/s²: ~50 per 90 minutes

---

## Assumptions

1. Player age assumed as 30 years (for HR zone calculation using standard formula)
2. Player confirmed as outfield (not goalkeeper) based on pitch coverage map
3. Player assumed to have played the full 90 minutes (no substitution based on speed data)

---

## How to Run the Python Script

```bash
# Clone the repository
git clone https://github.com/Flaviu-Pop/gps-player-kpi-analysis.git
cd gps-player-kpi-analysis

# Create and activate a virtual environment (optional but recommended)
python -m venv venv
source venv/bin/activate        # Mac/Linux
venv\Scripts\activate           # Windows


# Install dependencies
pip install -r requirements.txt

# Run python script for feature engineering
python feature_engineering.py
```

Input: `./data/gps_02.csv`.

Output: `./data/gps_02_acc_speeds_no.csv`.

---

## Tableau Dashboard

The packaged Tableau workbook (`.twbx`) is included in the repository
for anyone who wants to explore the full dashboard locally:

| File                                    | Description |
|-----------------------------------------|---|
| `tableau/GPS_KPIs Player_Analysis.twbx` | Packaged workbook — includes dashboard and data |

> Requires **Tableau Desktop** or the free **Tableau Public** desktop app to open.

---

## About the Author

Flaviu Pop is a Data Scientist/Machine Learning Engineer and Football Analyst with a PhD in Mathematics
and over 15 years of academic experience at Babeș-Bolyai University. He completed the Data Analytics in Sport course from 
Johan Cruyff Institute and is currently completing a Professional Diploma in Football Tactical Analysis at the
Barça Innovation Hub.

- 🔗 GitHub: [github.com/Flaviu-Pop](https://github.com/Flaviu-Pop)
- 🔗 LinkedIn: [linkedin.com/in/flaviu-pop-61b00369](https://www.linkedin.com/in/flaviu-pop-61b00369/)
- 🔗 Google Scholar: [scholar.google.com](https://scholar.google.com/citations?user=KgQVIt4AAAAJ&hl=en)

---

## License

This project is for educational and portfolio purposes.  
GPS data provided as part of the Johan Cruyff Institute Data Analytics in Sport course.

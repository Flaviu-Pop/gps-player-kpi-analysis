# Tableau Workbook — GPS Player KPI Analysis

**File:** `GPS_KPIs_Player_Analysis.twbx`  
**Tool:** Tableau Desktop / Tableau Public (free)  
**Data source:** `gps_02_acc_speeds_no.csv` (embedded inside the `.twbx`)

---

## How to Open

1. Download `GPS_KPIs_Player_Analysis.twbx` from this repository
2. Open it with **Tableau Desktop** or the free **[Tableau Public desktop app](https://public.tableau.com/en-us/s/download)**
3. The data is embedded — no additional files or connections needed

---

## Workbook Structure

The workbook contains **20 worksheets** organized around four analysis themes:

### KPI Summary
| Sheet | Description |
|---|---|
| `ALL KPIs` | Complete KPI overview for the full match |
| `H1 vs H2 KPIs` | Side-by-side comparison of first and second half KPIs |

### Heart Rate Analysis
| Sheet | Description |
|---|---|
| `HR KPIs` | Heart rate summary statistics (AVG, MIN, MAX) |
| `HR Zones` | Time spent in each HR zone (Zone 0–5) |
| `HR per Half` | HR distribution split by first and second half |
| `HR vs Total Distance` | HR correlated with cumulative distance over time |
| `HR vs MID & HID` | HR correlated with medium and high intensity distance |
| `HR vs Sprints` | HR correlated with sprint activity |
| `HR vs Acc & Dec` | HR correlated with acceleration/deceleration events |

### Speed Analysis
| Sheet | Description |
|---|---|
| `Speed KPIs` | Speed summary statistics (AVG, MAX) |
| `Speed Zones` | Time, count, and distance per speed zone |
| `Speed per Game` | Speed time-series across the full match |
| `Speed per Half` | Speed distribution split by first and second half |

### Acceleration & Deceleration Analysis
| Sheet | Description |
|---|---|
| `Acc & Dec` | Full-match acceleration and deceleration event counts |
| `Acc & Dec per Half` | Acc/Dec events split by first and second half |
| `Distance per Half` | Distance covered per half |
| `MID & HID per Half` | Medium and high intensity distance per half |

### Pitch Coverage Maps
| Sheet | Description |
|---|---|
| `Picture - Pitch Zones Covered` | Full-match GPS pitch coverage map |
| `Picture - 1st & 2nd Half` | Pitch coverage split view by half |
| `Picture - Split by 1st & 2nd Half` | Detailed pitch zone breakdown by half |

---

## Calculated Fields

The workbook uses the following key calculated fields built on top of the processed CSV data:

| Field | Description |
|---|---|
| `Distance (km)` | Cumulative distance computed from speed values |
| `HR Zones` | HR zone classification (Zone 0–5) based on age-adjusted formula |
| `Speed Zones` | Speed zone classification (0–15, 15–20, 20–25, 25–30, >30 km/h) |
| `HALF` | First / second half classification based on timestamp |
| `Sprints - Speed >25 (#)` | Sprint count (speed threshold crossing ≥25 km/h) |
| `Accelerations >3 / >4 (#)` | Count of peak acceleration events above threshold |
| `Decelerations >3 / >4 (#)` | Count of peak deceleration events below threshold |
| `HIDistance - Speed >30 (km)` | High intensity distance at speed >30 km/h |
| `MIDistance - Speed >15 (km)` | Medium intensity distance at speed >15 km/h |

---

## Notes

- Player age assumed as **30 years** for HR zone calculation
- Data recorded at **0.1-second intervals** (59,332 rows)
- Match date: **31 October 2018**, Switzerland
- Player confirmed as **outfield** (not goalkeeper) based on pitch coverage maps

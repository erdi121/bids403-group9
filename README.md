# Deliverable Week 9 – Core app (Checkpoint 4)

Group No. 9 · BIDS 403 Student Lab · Track C (Streamlit)

## What the app shows (syllabus: 3 KPIs, 1 time series, 1 categorical breakdown)
- **3 KPIs:** sales (gross sales of SALE lines, Week 8 M01), orders (M04), average order value (M05), each with the change against the previous trading year.
- **1 time series:** A. monthly sales, this trading year against last (Q1).
- **1 categorical breakdown:** B. top 8 markets outside the UK (Q2), with the UK share above it.
- One control: trading year (TY2011 / TY2010). Trading year = December to November (Week 8, L02). December 2011 is left out because the data end on 9 Dec 2011.

## Files
| File | What it is |
|---|---|
| `app.py` | The Streamlit app |
| `daily_summary.csv` | One row per day and country (3,160 rows, 110 KB): gross sales, returns, orders |
| `build_summary.py` | Builds `daily_summary.csv` from the 25 cleaned monthly CSVs of Week 3 |
| `requirements.txt` | Python packages with the tested versions: streamlit 1.69.0, pandas 3.0.5, altair 6.4.0 |

The app reads the small summary, not the 1-million-line cleaned file, so it starts fast on the free Streamlit Community Cloud.
Orders can be added across days and countries because every invoice has one date and one country.

## Run it on a laptop (backup demo)
1. Install Python 3.11 or newer.
2. Put the four files in one folder, open a terminal there and run:
   ```
   pip install -r requirements.txt
   streamlit run app.py
   ```
3. The app opens in the browser at http://localhost:8501.

To rebuild the summary: put the 25 `online_retail_clean_YYYY-MM.csv` files (Deliverable Week 3, unzipped) in a folder `data` next to the script, then run `python build_summary.py data`.

## Online version
- App: https://bids403-group9.streamlit.app (Streamlit Community Cloud)
- Code: https://github.com/erdi121/bids403-group9

## Checks (all match earlier weeks)
| Figure (TY2011) | App | Week 6 / Week 8 |
|---|---|---|
| Sales | £9.56m (£9,555,544.80), +1.7% | £9,555,544.80, +1.69% |
| Orders | 18,956, -4.0% | 18,956, -3.99% |
| Average order value | £504.09, +5.9% | £504.09, +5.91% |
| UK share | 84.5% | 84.52% |
| Netherlands / Ireland / Germany | £272k / £264k / £198k | same (Week 5 J2, Week 6 chart B) |
| November 2011 / 2010 | £1.45m / £1.43m | £1,452,115.98 / £1,429,700.78 (Week 4 Q1) |

## Next (Week 10)
Second page (operational drill-down) and the filters from the Week 6 wireframe: date range, region, country, customer type.

Data: Chen, D. (2012). Online Retail II [Dataset]. UCI Machine Learning Repository. https://doi.org/10.24432/C5CG6D (CC BY 4.0).
AI use is recorded in the group's AI Assistance Record (Week 9 row).

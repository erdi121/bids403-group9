# Deliverable Week 9 – Core app (Checkpoint 4)

Group No. 9 · BIDS 403 Student Lab · Track C (Streamlit)

- **App:** https://bids403-group9.streamlit.app
- **Code:** https://github.com/erdi121/bids403-group9

If the page says the app has gone to sleep, press "Yes, get this app back up!" and wait for it to start.

## What the app shows
| The syllabus asks for | In the app | Week 1 question it answers |
|---|---|---|
| Three KPIs | Sales (gross), orders and average order value, each with the change against the year before | 1 |
| One time-series chart | A. Monthly trend of sales, orders or order value, this trading year against the last | 1 |
| One categorical breakdown chart | B. Top 8 markets outside the UK, with the change against the year before | 2 |

1. **Performance:** how do revenue, orders and order value move by month and year on year?
2. **Markets:** which foreign markets grow fastest, and how many customers carry each? (Customers per market follow on Page 2 in Week 10.)

The layout, colours and chart library (Matplotlib) follow Page 1 of our Week 6 wireframe. The metric definitions are those of our Week 8 sheet: M01 gross sales, M04 orders, M05 average order value, L02 trading year (December to November). December 2011 is left out because the data end on 9 December 2011.

## Run it on a laptop
1. Install Python 3.11 or newer.
2. Put `app.py`, `daily_summary.csv` and `requirements.txt` in one folder and open a terminal there.
3. Run:
   ```
   pip install -r requirements.txt
   python -m streamlit run app.py
   ```
4. The app opens in the browser at http://localhost:8501.

## Files
| File | What it is |
|---|---|
| `app.py` | The Streamlit app |
| `daily_summary.csv` | One row per day and country (3,160 rows): gross sales, returns, orders. No customer IDs |
| `build_summary.py` | Makes `daily_summary.csv` from the 25 cleaned monthly CSVs of Week 3 |
| `requirements.txt` | The tested package versions: streamlit 1.69.0, pandas 3.0.5, matplotlib 3.11.2 |

To rebuild the summary, put the 25 unzipped `online_retail_clean_YYYY-MM.csv` files of Week 3 in a folder `data` next to the script and run `python build_summary.py data`.

## Checks
Every number in the app was recalculated directly from the Week 3 cleaned files, without the summary: all 24 months, the KPIs and the eight markets are the same.

| TY2011 | App | Earlier weeks |
|---|---|---|
| Sales | £9.56m, +1.7% | £9,555,544.80, +1.69% (Week 8) |
| Orders | 18,956, -4.0% | 18,956, -3.99% (Week 8) |
| Average order value | £504.09, +5.9% | £504.09, +5.91% (Week 8) |
| November sales | £1.45m | £1,452,115.98 (Week 4, Q1) |
| Netherlands / Ireland / Germany | £272k +2.4% / £264k -25.2% / £198k +11.5% | the same (Week 5 J2, Week 6 chart B) |

## Next (Week 10)
Page 2, the operational drill-down, and the other filters from the Week 6 wireframe.

Data: Chen, D. (2012). Online Retail II [Dataset]. UCI Machine Learning Repository. https://doi.org/10.24432/C5CG6D (CC BY 4.0).
AI use is recorded in the group's AI Assistance Record.

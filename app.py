"""Group No. 9 - BIDS 403 Student Lab, Week 9 (Checkpoint 4): core app.
Page 1 Executive Overview from the Week 6 wireframe: 3 KPIs, 1 time series,
1 categorical breakdown. Metric definitions follow the Week 8 sheet
(M01 gross sales, M04 orders, M05 average order value, L02 trading year).
Data: UCI Online Retail II (Chen, 2012), CC BY 4.0, cleaned in Week 3."""
import altair as alt
import pandas as pd
import streamlit as st

st.set_page_config(page_title="Online Retail II - Executive Overview", layout="wide")


@st.cache_data
def load():
    d = pd.read_csv("daily_summary.csv", parse_dates=["date"])
    # L02 trading year: December to November, named by the year it ends in.
    d["trading_year"] = d["date"].dt.year + (d["date"].dt.month == 12).astype(int)
    d = d[d["trading_year"].isin([2010, 2011])]   # Dec 2011 is incomplete (ends 9 Dec)
    # Month position inside the trading year: Dec = 1 ... Nov = 12
    d["month_no"] = (d["date"].dt.month % 12) + 1
    return d


d = load()
MONTHS = ["Dec", "Jan", "Feb", "Mar", "Apr", "May", "Jun",
          "Jul", "Aug", "Sep", "Oct", "Nov"]

st.title("Online Retail II: Executive Overview")
st.caption("UK online gift-ware retailer · trading year = December to November · "
           "sales = gross sales of SALE lines (Week 8, M01)")

ty = st.selectbox("Trading year", [2011, 2010], format_func=lambda y: f"TY{y}")
cur, prev = d[d.trading_year == ty], d[d.trading_year == ty - 1]


def kpis(x):
    sales, orders = x.gross_sales.sum(), x.orders.sum()
    return sales, orders, (sales / orders if orders else 0)


s, o, a = kpis(cur)
c1, c2, c3 = st.columns(3)
if len(prev):
    ps, po, pa = kpis(prev)
    c1.metric("Sales", f"£{s/1e6:.2f}m", f"{(s/ps-1)*100:+.1f}% vs TY{ty-1}")
    c2.metric("Orders", f"{o:,.0f}", f"{(o/po-1)*100:+.1f}% vs TY{ty-1}")
    c3.metric("Average order value", f"£{a:,.2f}", f"{(a/pa-1)*100:+.1f}% vs TY{ty-1}")
else:
    c1.metric("Sales", f"£{s/1e6:.2f}m")
    c2.metric("Orders", f"{o:,.0f}")
    c3.metric("Average order value", f"£{a:,.2f}")
    st.caption("TY2010 is the first full trading year, so there is no comparison.")

left, right = st.columns([3, 2])

with left:
    st.subheader("A. Monthly sales, this year vs last year (Q1)" if len(prev)
                 else f"A. Monthly sales in TY{ty} (Q1)")
    m = (d[d.trading_year.isin([ty, ty - 1])]
         .groupby(["trading_year", "month_no"]).gross_sales.sum().reset_index())
    m["Month"] = m.month_no.map(lambda i: MONTHS[i - 1])
    m["Year"] = "TY" + m.trading_year.astype(str)
    st.altair_chart(
        alt.Chart(m).mark_line(point=True).encode(
            x=alt.X("Month:N", sort=MONTHS, title=None),
            y=alt.Y("gross_sales:Q", title="Sales (£)"),
            color=alt.Color("Year:N", scale=alt.Scale(
                domain=[f"TY{ty}", f"TY{ty-1}"] if len(prev) else [f"TY{ty}"],
                range=["#1f5fa8", "#9aa5b1"])),
            tooltip=["Year", "Month", alt.Tooltip("gross_sales:Q", format=",.0f")]),
        width="stretch")

with right:
    st.subheader("B. Top 8 markets outside the UK (Q2)")
    uk = cur[cur.country == "United Kingdom"].gross_sales.sum()
    st.caption(f"United Kingdom: {uk/s*100:.1f}% of sales in TY{ty} (left out to show the rest)")
    b = (cur[cur.country != "United Kingdom"].groupby("country").gross_sales.sum()
         .nlargest(8).reset_index())
    st.altair_chart(
        alt.Chart(b).mark_bar(color="#1f5fa8").encode(
            x=alt.X("gross_sales:Q", title="Sales (£)"),
            y=alt.Y("country:N", sort="-x", title=None),
            tooltip=["country", alt.Tooltip("gross_sales:Q", format=",.0f")]),
        width="stretch")

st.caption("Source: Chen, D. (2012). Online Retail II [Dataset]. UCI Machine Learning "
           "Repository, https://doi.org/10.24432/C5CG6D (CC BY 4.0). "
           "Built by Group No. 9 with AI help, recorded in our AI Assistance Record.")

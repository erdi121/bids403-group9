"""Deliverable Week 9 (Checkpoint 4) - Group No. 9, BIDS 403 Student Lab, Track C.

Executive overview with 3 KPIs, 1 time-series chart and 1 categorical breakdown chart.
Layout and colours: Page 1 of our Week 6 wireframe. Metric definitions: our Week 8 sheet
(M01 gross sales, M04 orders, M05 average order value, L02 trading year).
Data: UCI Online Retail II (Chen, 2012), CC BY 4.0, cleaned in Week 3."""
import pandas as pd
import streamlit as st
from matplotlib.figure import Figure
from matplotlib.ticker import FuncFormatter

st.set_page_config(page_title="Online Retail II - Executive Overview", layout="wide")

MONTHS = ["Dec", "Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov"]

# Same colours as Weeks 6 and 7. In dark mode the text and the blue are lighter so they stay readable.
dark = st.context.theme.type == "dark"
INK = "#E5E7EB" if dark else "#374151"
BLUE = "#60A5FA" if dark else "#2563EB"
GREY, ORANGE = "#9CA3AF", "#EA580C"


@st.cache_data
def load():
    """Read the daily summary made by build_summary.py and add the trading year and month."""
    d = pd.read_csv("daily_summary.csv", parse_dates=["date"])
    month = d["date"].dt.month
    d["trading_year"] = d["date"].dt.year + (month == 12)   # L02: December belongs to the next year
    d["month_no"] = month % 12                              # Dec = 0, Jan = 1 ... Nov = 11
    return d[d["trading_year"].isin([2010, 2011])]          # December 2011 stops on the 9th: left out


def kpis(x):
    """Gross sales (M01), orders (M04) and average order value (M05) of the rows in x."""
    sales, orders = x["gross_sales"].sum(), x["orders"].sum()
    return sales, orders, sales / orders


def new_chart(width, height):
    """An empty Matplotlib chart in our style: no frame, see-through background."""
    fig = Figure(figsize=(width, height), facecolor="none")
    ax = fig.subplots()
    ax.set_facecolor("none")
    ax.spines[:].set_visible(False)
    ax.tick_params(colors=INK, length=0)
    return fig, ax


# ---------------------------------------------------------------- filter and page header
d = load()
with st.sidebar:
    st.header("Filter")
    ty = st.radio("Trading year", [2011, 2010], format_func=lambda y: f"TY{y}", horizontal=True)
    st.caption("Every number and chart compares the chosen trading year (December to November) with the year before.")

st.title("Online Retail II: Executive Overview")
now, before = d[d["trading_year"] == ty], d[d["trading_year"] == ty - 1]
compare = len(before) > 0                                   # TY2010 has no earlier year
st.caption(f"TY{ty} = 1 December {ty - 1} to 30 November {ty} · all markets · "
           + (f"compared with TY{ty - 1}" if compare else "first full year in the data, so no comparison"))

# ---------------------------------------------------------------- 3 KPIs (question 1)
names = ["Sales (gross)", "Orders", "Average order value"]
notes = ["Value of all sale lines, before returns (M01)", "Number of sales invoices (M04)", "Sales ÷ orders (M05)"]
values = kpis(now)
texts = [f"£{values[0] / 1e6:.2f}m", f"{values[1]:,}", f"£{values[2]:,.2f}"]
for i, box in enumerate(st.columns(3)):
    change = f"{values[i] / kpis(before)[i] - 1:+.1%} vs TY{ty - 1}" if compare else None
    box.metric(names[i], texts[i], change, help=notes[i], border=True)
st.markdown("**Question 1 (Performance):** how do revenue, orders and order value move by month and year on year? "
            "The three KPIs answer it for the whole year, chart A month by month.")

left, right = st.columns([4, 3], gap="large")

# ---------------------------------------------------------------- A. time series (question 1)
with left:
    st.subheader("A. Monthly trend" + (f", TY{ty} against TY{ty - 1}" if compare else f", TY{ty}"))
    show = st.radio("Chart A shows", ["Sales", "Orders", "Order value"], horizontal=True)

    monthly = d.groupby(["trading_year", "month_no"])[["gross_sales", "orders"]].sum()
    monthly["order_value"] = monthly["gross_sales"] / monthly["orders"]
    column, label = {"Sales": ("gross_sales", "Gross sales (£ millions)"), "Orders": ("orders", "Number of orders"),
                     "Order value": ("order_value", "Average order value (£)")}[show]

    def write(v, decimals=1):
        """Turn a number into text for chart A, for example £1.4m, 2,800 or £504."""
        return {"Sales": f"£{v / 1e6:.{decimals}f}m", "Orders": f"{v:,.0f}", "Order value": f"£{v:,.0f}"}[show]

    fig, ax = new_chart(6.6, 3.9)
    if compare:
        ax.plot(MONTHS, monthly.loc[ty - 1, column], color=GREY, ls="--", lw=2, marker="o", ms=4, label=f"TY{ty - 1}")
    line = monthly.loc[ty, column]
    ax.plot(MONTHS, line, color=BLUE, lw=2.6, marker="o", ms=5, label=f"TY{ty}")
    ax.annotate(f"{MONTHS[line.idxmax()]}: {write(line.max(), 2)}", (line.idxmax(), line.max()), xytext=(0, 9),
                textcoords="offset points", ha="center", color=BLUE, fontweight="bold")
    ax.set_ylim(0, monthly[column].max() * 1.12)
    ax.yaxis.set_major_formatter(FuncFormatter(lambda v, _: write(v)))
    ax.set_xlabel("Month of the trading year", color=INK)
    ax.set_ylabel(label, color=INK)
    ax.grid(axis="y", color=GREY, alpha=0.3)
    ax.legend(loc="lower left", bbox_to_anchor=(0, 1), ncols=2, frameon=False, labelcolor=INK)
    st.pyplot(fig)

# ---------------------------------------------------------------- B. categorical breakdown (question 2)
with right:
    st.subheader("B. Top 8 markets outside the UK")
    st.markdown("**Question 2 (Markets):** which foreign markets grow fastest, and how many customers carry each?")

    by_country = now.groupby("country")["gross_sales"].sum()
    top8 = by_country.drop("United Kingdom").nlargest(8)
    fig, ax = new_chart(4.4, 4.2)
    ax.barh(top8.index, top8 / 1000, color=GREY)
    ax.invert_yaxis()                                       # largest market on top
    ax.set_xlim(0, top8.max() / 1000 * 1.75)                # room for the change column
    ax.set_xticks([])                                       # every bar carries its own value
    ax.set_xlabel(f"Gross sales in TY{ty} (£ thousands)", color=INK)
    for i, sales in enumerate(top8):
        ax.text(sales / 1000, i, f" £{sales / 1000:,.0f}k", va="center", color=INK)
    if compare:
        growth = top8 / before.groupby("country")["gross_sales"].sum()[top8.index] - 1
        for i, g in enumerate(growth):
            ax.text(ax.get_xlim()[1], i, f"{'▲' if g >= 0 else '▼'} {g:+.1%}", va="center", ha="right",
                    color=BLUE if g >= 0 else ORANGE, fontweight="bold")
        ax.set_title(f"change vs TY{ty - 1}", loc="right", fontsize=10, color=INK)
    st.pyplot(fig)

    uk = by_country["United Kingdom"] / by_country.sum()
    text = f"The UK makes {uk:.1%} of sales and is left out so the other markets can be compared. "
    if compare:
        best = growth.idxmax()
        text += (f"Fastest growth of these eight: {best} ({growth[best]:+.1%}, to £{top8[best] / 1000:,.0f}k). ")
    st.caption(text + "Customers per market follow on Page 2 (Week 10).")

st.divider()
st.caption("Source: Chen, D. (2012). Online Retail II [Dataset]. UCI Machine Learning Repository, "
           "https://doi.org/10.24432/C5CG6D (CC BY 4.0). Built by Group No. 9 with AI help, "
           "recorded in our AI Assistance Record.")

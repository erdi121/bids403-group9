"""Week 9: build the small daily summary the app reads.
Input: the 25 cleaned monthly CSVs from Deliverable Week 3 (folder ../data or argument).
Output: daily_summary.csv (one row per day x country)."""
import glob, sys
import pandas as pd

folder = sys.argv[1] if len(sys.argv) > 1 else "../data"
files = sorted(glob.glob(f"{folder}/online_retail_clean_*.csv"))
assert len(files) == 25, f"expected 25 monthly files, found {len(files)}"
df = pd.concat(pd.read_csv(f, dtype={"invoice_no": str, "customer_id": str}) for f in files)
assert len(df) == 1_021_268, "row count differs from Week 3 output"
df["date"] = pd.to_datetime(df["invoice_date"]).dt.date
sale = df["line_type"] == "SALE"
df["gross_sales"] = df["line_value"].where(sale, 0.0)
df["returns"] = df["line_value"].where(~sale, 0.0)          # negative values
df["sale_invoice"] = df["invoice_no"].where(sale)            # orders = SALE invoices

out = (df.groupby(["date", "country"])
         .agg(gross_sales=("gross_sales", "sum"), returns=("returns", "sum"),
              orders=("sale_invoice", "nunique"))
         .reset_index())
out[["gross_sales", "returns"]] = out[["gross_sales", "returns"]].round(2)
out.to_csv("daily_summary.csv", index=False)
print(len(out), "rows written; gross sales", round(out.gross_sales.sum(), 2))

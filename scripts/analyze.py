"""Clean, analyse and visualise the generated e-commerce sample data."""
from pathlib import Path
import json
import pandas as pd
import matplotlib.pyplot as plt

ROOT = Path(__file__).resolve().parents[1]
DATA, OUT = ROOT / "data", ROOT / "outputs"
OUT.mkdir(exist_ok=True)

required = ["orders.csv", "order_items.csv", "customers.csv", "products.csv"]
missing = [name for name in required if not (DATA / name).exists()]
if missing:
    raise SystemExit("Missing data files. Run: python scripts/generate_data.py")

orders = pd.read_csv(DATA / "orders.csv", parse_dates=["order_date"])
items = pd.read_csv(DATA / "order_items.csv")
customers = pd.read_csv(DATA / "customers.csv")
products = pd.read_csv(DATA / "products.csv")

# Basic validation and cleaning
orders = orders.drop_duplicates(subset="order_id")
items = items.dropna(subset=["order_id", "product_id", "quantity", "unit_price"])
items = items[(items.quantity > 0) & (items.unit_price >= 0)].copy()
orders["delivery_date"] = orders["order_date"] + pd.to_timedelta(orders.delivery_days, unit="D")

sales = (items.merge(orders, on="order_id")
         .merge(products[["product_id", "category", "product_name"]], on="product_id")
         .merge(customers[["customer_id", "city"]], on="customer_id"))
sales = sales[sales.order_status == "Delivered"].copy()
sales["month"] = sales.order_date.dt.to_period("M").astype(str)

revenue = float(sales.line_revenue.sum())
order_count = int(sales.order_id.nunique())
aov = revenue / order_count if order_count else 0
customer_orders = sales.groupby("customer_id").order_id.nunique()
repeat_share = float((customer_orders > 1).mean() * 100) if len(customer_orders) else 0
avg_delivery = float(orders.loc[orders.order_status == "Delivered", "delivery_days"].mean())

monthly = sales.groupby("month", as_index=False).line_revenue.sum()
category = sales.groupby("category", as_index=False).line_revenue.sum().sort_values("line_revenue", ascending=False)
top_products = sales.groupby("product_name", as_index=False).line_revenue.sum().nlargest(10, "line_revenue")

kpis = {
    "total_revenue": round(revenue, 2),
    "delivered_orders": order_count,
    "average_order_value": round(aov, 2),
    "repeat_customer_share_percent": round(repeat_share, 2),
    "average_delivery_days": round(avg_delivery, 2),
    "data_type": "synthetic demonstration data"
}
(OUT / "kpi_summary.json").write_text(json.dumps(kpis, indent=2))

def save_bar(data, x, y, title, filename, horizontal=False):
    plt.figure(figsize=(10, 5))
    if horizontal:
        plt.barh(data[x].astype(str), data[y])
        plt.gca().invert_yaxis()
    else:
        plt.bar(data[x].astype(str), data[y])
        plt.xticks(rotation=35, ha="right")
    plt.title(title)
    plt.ylabel(y.replace("_", " ").title())
    plt.tight_layout()
    plt.savefig(OUT / filename, dpi=160)
    plt.close()

save_bar(monthly, "month", "line_revenue", "Monthly delivered revenue (synthetic)", "monthly_revenue.png")
save_bar(category, "category", "line_revenue", "Revenue by category (synthetic)", "category_revenue.png", True)
save_bar(top_products, "product_name", "line_revenue", "Top 10 products by revenue (synthetic)", "top_products.png", True)

print("Analysis complete. KPI summary:")
for key, value in kpis.items():
    print(f"  {key}: {value}")
print(f"Charts and KPI JSON saved to {OUT}")

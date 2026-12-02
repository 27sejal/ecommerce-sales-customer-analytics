"""Generate reproducible synthetic e-commerce data for this portfolio project."""
from pathlib import Path
import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data"
DATA.mkdir(exist_ok=True)
rng = np.random.default_rng(42)

n_customers, n_products, n_orders = 500, 60, 2500
customers = pd.DataFrame({
    "customer_id": [f"C{i:04d}" for i in range(1, n_customers + 1)],
    "city": rng.choice(["Pune", "Mumbai", "Nagpur", "Bengaluru", "Hyderabad", "Delhi"], n_customers),
    "state": rng.choice(["Maharashtra", "Karnataka", "Telangana", "Delhi"], n_customers),
    "signup_date": pd.to_datetime("2024-01-01") + pd.to_timedelta(rng.integers(0, 700, n_customers), unit="D")
})
categories = ["Electronics", "Home", "Fashion", "Beauty", "Sports", "Books"]
products = pd.DataFrame({
    "product_id": [f"P{i:03d}" for i in range(1, n_products + 1)],
    "product_name": [f"{c} Product {i:02d}" for i, c in enumerate(np.resize(categories, n_products), 1)],
    "category": np.resize(categories, n_products),
    "unit_price": np.round(rng.uniform(199, 8999, n_products), 2)
})
start = pd.Timestamp("2025-01-01")
order_dates = start + pd.to_timedelta(rng.integers(0, 365, n_orders), unit="D")
orders = pd.DataFrame({
    "order_id": [f"O{i:05d}" for i in range(1, n_orders + 1)],
    "customer_id": rng.choice(customers.customer_id, n_orders),
    "order_date": order_dates,
    "order_status": rng.choice(["Delivered", "Delivered", "Delivered", "Cancelled", "Returned"], n_orders),
    "delivery_days": rng.integers(1, 13, n_orders)
})
items = []
for order in orders.itertuples(index=False):
    for product_idx in rng.choice(n_products, size=int(rng.integers(1, 4)), replace=False):
        product = products.iloc[product_idx]
        qty = int(rng.integers(1, 4))
        items.append((order.order_id, product.product_id, qty, product.unit_price, round(qty * product.unit_price, 2)))
order_items = pd.DataFrame(items, columns=["order_id", "product_id", "quantity", "unit_price", "line_revenue"])

customers.to_csv(DATA / "customers.csv", index=False)
products.to_csv(DATA / "products.csv", index=False)
orders.to_csv(DATA / "orders.csv", index=False, date_format="%Y-%m-%d")
order_items.to_csv(DATA / "order_items.csv", index=False)
print(f"Generated {len(orders):,} orders, {len(order_items):,} order lines, "
      f"{len(customers):,} customers and {len(products):,} products in {DATA}")

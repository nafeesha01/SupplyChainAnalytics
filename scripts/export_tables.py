import pandas as pd

# Load cleaned dataset
df = pd.read_csv(
    "data/cleaned/supply_chain_cleaned.csv",
    parse_dates=["order_date", "shipping_date"]
)

print(df.shape)
# ==========================
# Export Customers
# ==========================

customers = (
    df[
        [
            "customer_id",
            "customer_first_name",
            "customer_last_name",
            "customer_email",
            "customer_segment",
            "customer_city",
            "customer_state",
            "customer_country",
            "customer_zipcode"
        ]
    ]
    .drop_duplicates()
)

customers.to_csv(
    "data/processed/customers.csv",
    index=False
)

print("Customers:", customers.shape)
# ==========================================================
# Export Products
# ==========================================================

products = (
    df[
        [
            "product_id",
            "product_name",
            "category_id",
            "product_price",
            "product_status"
        ]
    ]
    .drop_duplicates()
)

products.to_csv(
    "data/processed/products.csv",
    index=False
)

print("Products:", products.shape)
# ==========================================================
# Export Categories
# ==========================================================

categories = (
    df[
        [
            "category_id",
            "category_name"
        ]
    ]
    .drop_duplicates()
)

categories.to_csv(
    "data/processed/categories.csv",
    index=False
)
# ==========================================================
# Export Orders
# ==========================================================

orders = (
    df[
        [
            "order_id",
            "customer_id",
            "order_date",
            "shipping_date",
            "shipping_mode",
            "delivery_status",
            "order_status",
            "market",
            "order_region",
            "order_country",
            "order_state",
            "order_city"
        ]
    ]
    .drop_duplicates()
)

orders.to_csv(
    "data/processed/orders.csv",
    index=False
)

print("Orders:", orders.shape)
# ==========================================================
# Export Order Items
# ==========================================================

order_items = (
    df[
        [
            "order_item_id",
            "order_id",
            "product_id",
            "order_item_quantity",
            "sales",
            "order_item_total",
            "order_item_discount",
            "order_item_discount_rate",
            "order_profit_per_order",
            "order_item_profit_ratio"
        ]
    ]
    .copy()
)

# Rename columns to match database schema
order_items = order_items.rename(columns={
    "order_item_quantity": "quantity",
    "order_item_discount": "discount",
    "order_item_discount_rate": "discount_rate",
    "order_profit_per_order": "profit",
    "order_item_profit_ratio": "profit_ratio"
})

order_items.to_csv(
    "data/processed/order_items.csv",
    index=False
)

print("Order Items:", order_items.shape)
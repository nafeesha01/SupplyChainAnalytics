import pandas as pd
from sqlalchemy import create_engine

# Change YOUR_PASSWORD to your MySQL password
engine = create_engine(
    "mysql+pymysql://root:Tamanna01@localhost:3306/supply_chain_analytics"
)


orders = pd.read_csv("data/processed/orders.csv")
order_items = pd.read_csv("data/processed/order_items.csv")


orders.to_sql(
    "orders",
    engine,
    if_exists="append",
    index=False,
    chunksize=1000
)

order_items.to_sql(
    "order_items",
    engine,
    if_exists="append",
    index=False,
    chunksize=1000
)

print("Import completed successfully!")
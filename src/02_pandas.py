import time
import pandas as pd
from cleaning import ID, log, save_log, clean_customers, clean_orders

t0 = time.perf_counter()
orders = pd.read_csv(f"data/orders_{ID}.csv")
cust = pd.read_json(f"data/customers_{ID}.jsonl", lines=True)
start_rows = len(orders)

cust = clean_customers(cust)
orders = clean_orders(orders)

assert cust["customer_id"].is_unique
merged = orders.merge(cust, on="customer_id", how="left", validate="m:1", indicator=True)
print(merged["_merge"].value_counts())
orphan = merged[merged["_merge"] == "left_only"]
print("musterisi tapilmayan sifaris:", len(orphan))
orphan.drop(columns=["_merge"]).to_csv("orphan_orders.csv", index=False)
good = merged[merged["_merge"] == "both"].drop(columns=["_merge"])
log("join: musterisi olmayan sifaris ayir", len(merged), len(good), len(orphan),
    "orphan_orders.csv-ye yazildi, analitikadan cixarildi")
save_log()
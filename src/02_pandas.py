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

comp = good[good["status"] == "completed"].copy()
comp["ay"] = comp["order_date"].dt.month
pivot = comp.pivot_table(index="city", columns="ay", values="amount", aggfunc="sum", fill_value=0).round(2)
print(pivot)
pivot.to_csv("pivot_city_month.csv")

g = good.sort_values(["customer_id", "order_date", "order_id"])
g["n"] = g.groupby("customer_id").cumcount() + 1
first2 = g[g["n"] <= 2].pivot(index="customer_id", columns="n", values="order_date").dropna()
gaps = (first2[2] - first2[1]).dt.days
print("2+ sifarisi olan musteri:", len(gaps), "| median gun:", gaps.median())

by_month = comp.groupby("ay")["amount"].sum()
by_city = comp.groupby("city")["amount"].sum()
cell = pivot.stack()
print("en cox gelir ayi:", by_month.idxmax(), round(by_month.max(), 2))
print("en cox gelir seheri:", by_city.idxmax(), round(by_city.max(), 2))
print("en cox gelir (seher, ay):", cell.idxmax(), cell.max())
print("baslangic setir:", start_rows, "| son setir (join sonrasi):", len(good), "| temiz sifaris:", len(orders))
print("vaxt:", round(time.perf_counter() - t0, 3))
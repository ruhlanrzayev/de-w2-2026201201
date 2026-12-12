import pandas as pd

ID = "2026201201"
orders = pd.read_csv(f"data/orders_{ID}.csv")
cust = pd.read_json(f"data/customers_{ID}.jsonl", lines=True)

for name, df in [("orders", orders), ("customers", cust)]:
    print(f"\n===== {name} =====")
    print("shape:", df.shape)
    df.info()
    print(df.isna().sum())

print(orders.describe(include="all"))
print(orders["status"].value_counts())
print(cust["city"].value_counts())
print(cust["phone"].str.extract(r"^(\D+)")[0].value_counts())
print(orders.sample(15, random_state=1))
print(orders["amount"].describe())
print("order dublikat:", orders.duplicated().sum(), "| customer dublikat:", cust.duplicated().sum())

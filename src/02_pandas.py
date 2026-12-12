import pandas as pd
from cleaning import ID, save_log, clean_orders

orders = pd.read_csv(f"data/orders_{ID}.csv")
orders = clean_orders(orders)
save_log()
print(len(orders))
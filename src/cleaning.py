import csv
import pandas as pd

LAST_DATE = pd.Timestamp("2026-12-31")
OUTLIER_LIMIT = 1000

ID = "2026201201"
LOG = []


def log(addim, evvel, sonra, tesir, sebeb):
    LOG.append([addim, evvel, sonra, tesir, sebeb])


def save_log():
    with open("cleaning_log.csv", "w", encoding="utf-8", newline="") as f:
        w = csv.writer(f)
        w.writerow(["addim", "evvel_setir", "sonra_setir", "tesir_eden_setir", "sebeb"])
        w.writerows(LOG)


def clean_orders(o):
    n = len(o)
    dup = o.duplicated().sum()
    o = o.drop_duplicates()
    log("orders: tam dublikat sil", n, len(o), dup, "eyni sifaris 2 defe yazilib")
    evvel = o["status"].copy()
    o["status"] = o["status"].str.lower()
    log("orders: status kicik herf", len(o), len(o), (evvel != o["status"]).sum(),
        "Completed ve completed ayri sayilirdi")
    n = len(o)
    bos = o["amount"].isna().sum()
    o = o[o["amount"].notna()]
    log("orders: amount bos (N/A) sil", n, len(o), bos, "mebleg yoxdur, doldurmaq uydurmaq olardi")
    n = len(o)
    neg = (o["amount"] < 0).sum()
    o = o[o["amount"] > 0]
    log("orders: menfi amount sil", n, len(o), neg, "sifaris meblegi menfi ola bilmez")
    o = o.copy()
    o["order_date"] = pd.to_datetime(o["order_date"], format="%d.%m.%Y")
    n = len(o)
    gel = (o["order_date"] > LAST_DATE).sum()
    o = o[o["order_date"] <= LAST_DATE]
    log("orders: 2026-dan sonraki tarix sil", n, len(o), gel, "data ili 2026, 15.03.2027 mumkun deyil")
    n = len(o)
    out = (o["amount"] > OUTLIER_LIMIT).sum()
    o = o[o["amount"] <= OUTLIER_LIMIT]
    log(f"orders: amount > {OUTLIER_LIMIT} outlier sil", n, len(o), out,
        "normal mebleg ~1-500, bunlar x500 sehvidir")
    return o
        
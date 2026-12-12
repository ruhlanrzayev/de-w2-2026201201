import statistics
import time
from datetime import date
import pandas as pd
import polars as pl
from cleaning import ID, OUTLIER_LIMIT, clean_customers, clean_orders

CITY_MAP = {
    "baki": "Bakı", "baku": "Bakı", "bakı": "Bakı",
    "gence": "Gəncə", "ganja": "Gəncə", "gəncə": "Gəncə",
    "sumqayıt": "Sumqayıt", "sumgait": "Sumqayıt",
    "lənkəran": "Lənkəran", "lankaran": "Lənkəran",
}


def polars_lazy():
    cust = (
        pl.scan_ndjson(f"data/customers_{ID}.jsonl")
        .unique(subset=["customer_id"], keep="first")
        .with_columns(
            pl.col("city").str.strip_chars().str.to_lowercase().replace_strict(CITY_MAP).alias("city")
        )
        .select("customer_id", "city")
    )
    orders = (
        pl.scan_csv(
            f"data/orders_{ID}.csv",
            null_values=["N/A"],
            schema_overrides={"amount": pl.Float64},
        )
        .unique()
        .with_columns(
            pl.col("status").str.to_lowercase(),
            pl.col("order_date").str.to_date("%d.%m.%Y"),
        )
        .filter(
            pl.col("amount") > 0,
            pl.col("amount") <= OUTLIER_LIMIT,
            pl.col("order_date") <= date(2026, 12, 31),
        )
    )
    return (
        orders.join(cust, on="customer_id", how="inner")
        .filter(pl.col("status") == "completed")
        .group_by("city", pl.col("order_date").dt.month().alias("ay"))
        .agg(pl.col("amount").sum().round(2).alias("gelir"))
    )


def pandas_run():
    orders = pd.read_csv(f"data/orders_{ID}.csv")
    cust = clean_customers(pd.read_json(f"data/customers_{ID}.jsonl", lines=True))
    orders = clean_orders(orders)
    good = orders.merge(cust, on="customer_id", how="inner", validate="m:1")
    comp = good[good["status"] == "completed"].copy()
    comp["ay"] = comp["order_date"].dt.month
    return comp.pivot_table(index="city", columns="ay", values="amount", aggfunc="sum", fill_value=0).round(2)


def median_time(fn, n=3):
    times = []
    for _ in range(n):
        t = time.perf_counter()
        fn()
        times.append(time.perf_counter() - t)
    return statistics.median(times)


lf = polars_lazy()
print(lf.explain(optimized=True))
long = lf.collect()
pl_pivot = long.pivot(on="ay", index="city", values="gelir").sort("city")
print(pl_pivot)

pd_pivot = pandas_run().sort_index()
pl_df = pl_pivot.select("city", *[str(i) for i in range(1, 13)]).to_pandas().set_index("city").fillna(0)
pl_df.columns = pl_df.columns.astype(int)
diff = (pl_df.sort_index() - pd_pivot).abs().max().max()
print("max ferq pandas vs polars:", diff)

import io, contextlib
with contextlib.redirect_stdout(io.StringIO()):
    t_pd = median_time(pandas_run)
t_pl = median_time(lambda: polars_lazy().collect())
print(f"pandas median: {t_pd:.3f} s | polars median: {t_pl:.3f} s | ferq: {t_pd / t_pl:.1f}x")

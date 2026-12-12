# REPORT - Hefte 2 (ID 2026201201)

## 1. Tanima: 3 subheli meqam
1. amount: minimum -310.81, maksimum 110820.00, median 32.93.
2. status: completed (15540) ve Completed (15307) ayri sayilir.
3. city: 4 seher 11 ferqli yazilisla verilib.

## Setir sayi
- Baslangic: orders 61553, customers 2226
- Temizlemeden sonra: orders 60469, customers 2201
- Join sonrasi analitika ucun: 59705

## Keyfiyyet olculeri
| Olcu | Problem | Say | Ne edildi |
|---|---|---|---|
| Tamliq | amount = N/A | 208 | silindi |
| Tamliq | email bos (tekrarsiz musterilerde) | 78 | saxlanildi, analitikada istifade olunmur |
| Unikalliq | orders tam dublikat | 352 | silindi |
| Unikalliq | customers tam dublikat | 25 | silindi |
| Duzgunluk | amount < 0 | 281 | silindi |
| Ardicilliq | seher adlari | 1372 | standartlasdirildi |
| Ardicilliq | Completed / completed | 15230 | kicik herfe salindi |
| Ardicilliq | telefon formati | 2201 | +994XXXXXXXXX |
| Vaxtinda olma | tarix 15.03.2027 | 115 | silindi |
| Deqiqlik | amount > 1000 | 128 | silindi |

## Atilan setir qruplari
| Qrup | Say | Sebeb |
|---|---|---|
| Orders tam dublikat | 352 | eyni sifaris 2 defe yazilib |
| amount = N/A | 208 | mebleg yoxdur |
| amount < 0 | 281 | menfi sifaris meblegi |
| Tarix 2027 | 115 | data ili 2026 |
| amount > 1000 | 128 | ehtimal olunan x500 sehvi |
| Musterisi yoxdur | 764 | musteri cedvelinde id yoxdur (id 2202-2231) |
| Customers dublikat | 25 | eyni musteri 2 defe |

## Birlesdirme
764 sifarisin musterisi tapilmadi. Onlar output/orphan_orders.csv faylina ayrildi, cunki seheri melum deyil.
Musteri dublikatlari silinmese: join 59705 evezine 60353 setir verir, tamamlanmis gelir 15522.04 artiq gorunur.

## Outlier-ler
128 setir silindi. Qalan musbet meblegler arasinda 99.9-cu persentil 387.82, maksimum 819.58-dir.
Silinenlerin minimumu 1260.00-dir. 1000 heddi menim secimimdir:
500 heddi ile temiz sifaris 60451, 700 ile 60463, 1000 ile 60469, 5000 ile 60479 olur.

## Netice
- Median gun (1-ci ve 2-ci sifaris arasi): 9.0 (2201 musteri)
- En cox gelir ayi: 7 (iyul) - 118195.30
- En cox gelir seheri: Sumqayit - 355092.61
- En cox gelir (seher, ay): Sumqayit, mart - 32859.55

## pandas vs Polars
Neticeler eynidir (max ferq 0.0). 3 olcmenin medianı: pandas ____ s, Polars ____ s, ferq ____ x.
Muqayise tam beraber deyil: pandas telefonu da temizleyir ve log saylarini hesablayir.

### explain()
```
AGGREGATE[maintain_order: false]
  [col("amount").sum().round().alias("gelir")] BY [col("city"), col("order_date").dt.month().alias("ay")]
  FROM
  simple π 3/3 ["city", "order_date", "amount"]
    INNER JOIN:
    LEFT PLAN ON: [col("customer_id")]
      simple π 3/3 ["order_date", "amount", ... 1 other column]
        FILTER (col("order_date") <= 2026-12-31) & (col("status") == "completed")
        FROM
          simple π 4/4 ["order_date", "amount", ... 2 other columns]
             WITH_COLUMNS:
             [col("status").str.to_lowercase(), col("order_date").str.strptime(["raise"])] 
              simple π 4/4 ["customer_id", "order_date", ... 2 other columns]
                UNIQUE[maintain_order: false, keep_strategy: Any] BY None
                  Csv SCAN [data/orders_2026201201.csv]
                  PROJECT */5 COLUMNS
                  SELECTION: (col("amount") > 0.0) & (col("amount") <= 1000.0)
                  ESTIMATED ROWS: 77995
    RIGHT PLAN ON: [col("customer_id")]
       WITH_COLUMNS:
       [col("city").str.strip_chars([null]).str.to_lowercase().replace_strict([["baki", "baku", … "lankaran"], ["Bakı", "Bakı", … "Lənkəran"]])] 
        UNIQUE[maintain_order: false, keep_strategy: First] BY Some(["customer_id"])
          NDJson SCAN [data/customers_2026201201.jsonl]
          PROJECT 2/4 COLUMNS
    END INNER JOIN
```

## Sinadigim meslehetler
- df.sample(15, random_state=1): tesadufi setirlerde head()-de gorunmeyen gelecek tarix (24.12.2026) cixdi.
- df.describe(include="all"): amount sutununda menfi minimum ve 110820 maksimum bir baxisda gorundu.

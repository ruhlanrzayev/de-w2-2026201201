# DECISIONS

## 1. Bos (N/A) amount: silmek, doldurmaq yox
- Secim: 208 setir silindi.
- Redd edilen alternativ: median ile doldurmaq.
- Sebeb: sifaris meblegi gelir hesabinin esasidir, uydurma mebleg gelir cedvelini deyisir. 208 setir butun datanin 0.3%-i.

## 2. Menfi amount: silmek
- Secim: 281 setir silindi (dublikatlardan sonra).
- Redd edilen alternativ: abs() ile musbete cevirmek.
- Sebeb: menfi mebleg qaytarma ola biler, sifaris deyil; isaresini deyismek mebleg haqqinda fərziyyedir.

## 3. Outlier: amount > 1000 silmek
- Secim: 128 setir silindi.
- Redd edilen alternativ: 500-e bolmek (generatorda x500 gorundu).
- Sebeb: real datada sehvin nece yarandigi mene melum olmaz, bolmek tehlukelidir. 1000-den asagi musbet meblegler 819.58-e qeder gedir (99.9-cu persentil 387.82), silinenler 1260-dan baslayir.
- Qeyd: x500 sehvi neticesinde 1000-den asagi qalan setir varsa (cox kicik mebleg), bu qayda onu tutmur.

## 4. Gelecek tarix: 2026-dan sonrakini silmek
- Secim: 15.03.2027 tipli 115 setir silindi, 13-28 Dekabr 2026 saxlanildi.
- Redd edilen alternativ: bugunden (12.12.2026) sonrakinin hamisini silmek.
- Sebeb: data ili 2026-dir, generator butun ayin 1-28-ni yaradir; bugunden sonraki 2928 setri silmek datanin ozunu pozar. Yalniz 2027 aciq-aydin sehvdir.

## 5. Musterisi tapilmayan sifarisler: ayirmaq
- Secim: 764 sifaris output/orphan_orders.csv-ye yazildi, analitikadan cixarildi.
- Redd edilen alternativ: "Namelum" seher ile saxlamaq.
- Sebeb: seher × ay cedveli seherdir, seheri bilinmeyen setir ora aid deyil. Silmedim ki, itki gorunsun.

## 6. Dublikat musteri: ilk setri saxlamaq
- Secim: 25 tam eyni setir; drop_duplicates.
- Redd edilen alternativ: dublikatlari saxlamaq.
- Sebeb: eks halda join 648 elave setir yaradir ve tamamlanmis gelir 15522.04 sisir (validate="m:1" bunu tutur).

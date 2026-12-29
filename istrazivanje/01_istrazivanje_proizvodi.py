# Databricks notebook source
# MAGIC %sql
# MAGIC CREATE OR REPLACE TABLE brzakorpa_dev.raw.raw_proizvodi AS
# MAGIC SELECT *,
# MAGIC        _metadata.file_name AS ime_fajla
# MAGIC FROM read_files('/Volumes/brzakorpa_dev/raw/fajlovi/proizvodi.csv', format => 'csv', sep => ';', header => true, inferColumnTypes => false, multiline => true);

# COMMAND ----------

# MAGIC %sql
# MAGIC SELECT COUNT(*) AS broj_validnih_redova FROM brzakorpa_dev.raw.raw_proizvodi;

# COMMAND ----------

# 1.2 Nalazi
# Nalaz je sve što utiče na to kako će tabele izgledati: vrednost koja nedostaje, ista stvar zapisana na dva načina, red koji se ponavlja, veza koja ne nalazi par. „Fajl je velik" nije nalaz.

# Pronađite najmanje dva nalaza po izvoru. Pitanja koja pomažu:

# Da li svi fajlovi istog izvora imaju ista polja?
# Da li se ista stvar (kupac, proizvod, reklamacija) pojavljuje više puta? Da li je svaki put ista?
# Koje vrednosti ima svako polje sa malim brojem različitih vrednosti (status, kategorija, tip, placanje)?
# Koja polja su prazna, i koliko često?
# Da li se brojevi slažu: zbir stavki i ukupan iznos porudžbine; iznos porudžbine i order_value u dostavama?

# COMMAND ----------

# MAGIC %sql
# MAGIC DESCRIBE brzakorpa_dev.raw.raw_proizvodi;
# MAGIC -- pregled samih kolona u tabeli, tipovi tabela, u raw-u zadrzavamo stringove poput csv-a, pa cemo u refined da pretvaramo u tipove koji nam odgovaraju za dalju analizu podataka.

# COMMAND ----------

# MAGIC %sql
# MAGIC SELECT COUNT(*) AS redova,
# MAGIC   COUNT(DISTINCT id) AS razlicitih_id
# MAGIC FROM brzakorpa_dev.raw.raw_proizvodi;

# COMMAND ----------

# MAGIC %sql
# MAGIC SELECT id, naziv_proizvoda, tip, opis_proizvoda, kolicina_u_pakovanju,
# MAGIC   COUNT(*) AS puta
# MAGIC FROM brzakorpa_dev.raw.raw_proizvodi
# MAGIC GROUP BY ALL
# MAGIC HAVING COUNT(*) > 1;

# COMMAND ----------

import pandas as pd
df = spark.table("brzakorpa_dev.raw.raw_proizvodi").toPandas()
df = df.drop(columns=["_rescued_data", "ime_fajla"])
print("Polja:", list(df.columns))
print("Redova:", len(df))
s = df.astype("string").apply(lambda k: k.str.strip())
print("\nPotpuni duplikati:", s.duplicated().sum())
u = s.drop_duplicates()
print("Isti ID, različit sadržaj:", u["id"].dropna().duplicated().sum())
print("\nRedovi sa ponovljenim ID:")
d = s[s["id"].notna() & s["id"].duplicated(keep=False)]
print(d.sort_values("id").to_string())
print("\nPrazne vrednosti (broj):")
print((s.isna() | s.eq("")).sum())
for k in s.columns:
    if s[k].nunique() <= 20:
        print("\n", s[k].value_counts(dropna=False))

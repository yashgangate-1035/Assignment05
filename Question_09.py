#Find leaders whose current tenure started after 2020.

import pandas as pd

df = pd.read_csv("dataset.csv")
df["power_start_year"] = pd.to_numeric(df["political_leader"].str.extract(r"(\d{4})", expand=False), errors="coerce").astype("Int64")
mask = (df["power_start_year"] > 2020).fillna(False)
print(df.loc[mask, ["political_leader", "country_long", "power_start_year"]].drop_duplicates())

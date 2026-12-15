#Extract the four-digit year from political_leader into power_start_year. Preserve missing values safely.

import pandas as pd

df = pd.read_csv("dataset.csv")
df["power_start_year"] = pd.to_numeric(df["political_leader"].str.extract(r"(\d{4})", expand=False), errors="coerce").astype("Int64")
print(df[["political_leader", "power_start_year"]])

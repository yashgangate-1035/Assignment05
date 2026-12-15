#Calculate years_in_power using 2026.

import pandas as pd

df = pd.read_csv("dataset.csv")
df["power_start_year"] = pd.to_numeric(df["political_leader"].str.extract(r"(\d{4})", expand=False), errors="coerce").astype("Int64")
df["years_in_power"] = 2026 - df["power_start_year"]
print(df[["political_leader", "power_start_year", "years_in_power"]])

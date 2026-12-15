#Create leader_tenure_group with Short (under 5), Medium (5–10), Long (above 10), and Unknown for missing.

import pandas as pd

df = pd.read_csv("dataset.csv")
df["power_start_year"] = pd.to_numeric(df["political_leader"].str.extract(r"(\d{4})", expand=False), errors="coerce").astype("Int64")
df["years_in_power"] = 2026 - df["power_start_year"]

def tenure_group(years):
    if pd.isna(years):
        return "Unknown"
    if years < 5:
        return "Short"
    if years <= 10:
        return "Medium"
    return "Long"

df["leader_tenure_group"] = df["years_in_power"].apply(tenure_group)
print(df[["political_leader", "years_in_power", "leader_tenure_group"]])

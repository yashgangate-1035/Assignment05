#Create leader_experience with Beginner (under 5 years), Intermediate (5–10 years), and Experienced (above 10 years). Handle missing values.

import pandas as pd

df = pd.read_csv("dataset.csv")
df["power_start_year"] = pd.to_numeric(df["political_leader"].str.extract(r"(\d{4})", expand=False), errors="coerce").astype("Int64")
df["years_in_power"] = 2026 - df["power_start_year"]

def experience_level(years):
    if pd.isna(years):
        return "Unknown"
    if years < 5:
        return "Beginner"
    if years <= 10:
        return "Intermediate"
    return "Experienced"

df["leader_experience"] = df["years_in_power"].apply(experience_level)
print(df[["political_leader", "years_in_power", "leader_experience"]])

#Export the final engineered dataset to a new CSV file without the DataFrame index.

import pandas as pd

df = pd.read_csv("dataset.csv")
df["leader_first_name"] = df["political_leader"].str.strip().str.split().str[0]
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


def tenure_group(years):
    if pd.isna(years):
        return "Unknown"
    if years < 5:
        return "Short"
    if years <= 10:
        return "Medium"
    return "Long"

df["leader_experience"] = df["years_in_power"].apply(experience_level)
df["leader_tenure_group"] = df["years_in_power"].apply(tenure_group)
df["is_top_10_military"] = df["military_rank"].between(1, 10).astype(int)
df["city_country"] = df["city"] + ", " + df["country_long"]
df.to_csv("final_dataset.csv", index=False)
print("Final dataset exported to final_dataset.csv")
print(df.head())

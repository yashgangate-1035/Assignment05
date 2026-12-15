#Create city_country by joining city and country_long with a comma and space.

import pandas as pd

df = pd.read_csv("dataset.csv")
df["city_country"] = df["city"] + ", " + df["country_long"]
print(df[["city", "country_long", "city_country"]])

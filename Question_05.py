#Display all billionaire records where country_long is India.

import pandas as pd

df = pd.read_csv("dataset.csv")
india = df[df["country_long"].str.strip().str.lower() == "india"]
print(india)

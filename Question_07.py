#Find the top 5 countries by billionaire record count.

import pandas as pd

df = pd.read_csv("dataset.csv")
print(df["country_long"].value_counts().head(5))

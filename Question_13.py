#Display all records where currency is USD, ignoring case differences.

import pandas as pd

df = pd.read_csv("dataset.csv")
usd = df[df["currency"].str.strip().str.upper() == "USD"]
print(usd)

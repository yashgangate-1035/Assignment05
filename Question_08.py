#Create is_top_10_military with 1 for military rank 1–10 and 0 otherwise. Decide how you will treat missing ranks.

import pandas as pd

df = pd.read_csv("dataset.csv")
df["is_top_10_military"] = df["military_rank"].between(1, 10).astype(int)
print(df[["country_long", "military_rank", "is_top_10_military"]])

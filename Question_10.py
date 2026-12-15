#Find the continent with the lowest average military rank.

import pandas as pd

df = pd.read_csv("dataset.csv")
avg_rank = df.groupby("continent")["military_rank"].mean()
print(avg_rank)
print("Continent with the lowest average military rank:", avg_rank.idxmin())

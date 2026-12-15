#Extract only the first name of each political leader into a column named leader_first_name.

import pandas as pd

df = pd.read_csv("dataset.csv")
df["leader_first_name"] = df["political_leader"].str.strip().str.split().str[0]
print(df[["political_leader", "leader_first_name"]])

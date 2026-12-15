#Count the number of unique political leader names.

import pandas as pd

df = pd.read_csv("dataset.csv")
print(df["political_leader"].nunique())

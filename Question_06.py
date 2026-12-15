#Count billionaire records in each continent.

import pandas as pd

df = pd.read_csv("dataset.csv")
print(df["continent"].value_counts())

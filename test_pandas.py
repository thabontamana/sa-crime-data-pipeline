import pandas as pd

data = {"province": ["KZN", "Gauteng", "Western Cape"], "cases": [120, 200, 150]}
df = pd.DataFrame(data)
print(df)
print(df["cases"].sum())
import pandas as pd

path = "data/2026-2027_-_2nd_Quarter_WEB.xlsx"

df = pd.read_excel(path, sheet_name="RAW Data", header=None)
print(df.shape)
print(df.head(10).to_string())
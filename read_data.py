import os
import pandas as pd

files = os.listdir("data")
print("Files in data folder:", files)

path = "data/" + files[0]
xls = pd.ExcelFile(path)
print("Sheets:", xls.sheet_names)

df = pd.read_excel(path, sheet_name=0)
print(df.shape)
print(df.head())
import pandas as pd

df = pd.read_csv("cleaned_data.csv")

crimes = (
    df.groupby(["code", "crime"])["q2_2026"]
    .sum()
    .reset_index()
    .sort_values("code")
)
print(crimes.to_string())
import pandas as pd

path = "data/2026-2027_-_2nd_Quarter_WEB.xlsx"
raw = pd.read_excel(path, sheet_name="RAW Data", header=2)
print("Raw shape:", raw.shape)

# Pick the columns we need (by position) and give them clean names
cols = {
    2: "level", 4: "station", 5: "district", 6: "province",
    7: "crime", 8: "code", 34: "crime_group",
    12: "q2_2022", 16: "q2_2023", 20: "q2_2024",
    24: "q2_2025", 28: "q2_2026",
}
df = raw.iloc[:, list(cols.keys())].copy()
df.columns = list(cols.values())

print("\nRow levels in the file:")
print(df["level"].value_counts(dropna=False))

# Keep station rows only, so we don't double count
df = df[df["level"] == "Station"].copy()

# Tidy the text columns
for c in ["station", "district", "province", "crime", "crime_group"]:
    df[c] = df[c].astype(str).str.strip()
df["crime_group"] = df["crime_group"].str.lower()

# Make the number columns real numbers
num_cols = ["q2_2022", "q2_2023", "q2_2024", "q2_2025", "q2_2026"]
for c in num_cols:
    df[c] = pd.to_numeric(df[c], errors="coerce")

# Data quality checks
print("\nMissing values per column:")
print(df.isna().sum())
print("\nDuplicate station + crime rows:", df.duplicated(subset=["station", "crime"]).sum())

# Save the cleaned data
df.to_csv("cleaned_data.csv", index=False)
print("\nCleaned shape:", df.shape)

# Quick summaries for July to September 2026
print("\nTop 5 provinces:")
print(df.groupby("province")["q2_2026"].sum().sort_values(ascending=False).head(5))
print("\nTop 5 crimes:")
print(df.groupby("crime")["q2_2026"].sum().sort_values(ascending=False).head(5))
import pandas as pd

df = pd.read_csv("cleaned_data.csv")

community_17 = [
    "Murder", "Attempted murder", "Sexual offences",
    "Assault with the intent to inflict grievous bodily harm",
    "Common assault", "Common robbery",
    "Robbery with aggravating circumstances",
    "Arson", "Malicious damage to property",
    "Burglary at non-residential premises",
    "Burglary at residential premises",
    "Theft of motor vehicle and motorcycle",
    "Theft out of or from motor vehicle",
    "Stock-theft", "All theft not mentioned elsewhere",
    "Commercial crime", "Shoplifting",
]
police_action = [
    "Illegal possession of firearms and ammunition",
    "Drug-related crime",
    "Driving under the influence of alcohol or drugs",
    "Sexual offences detected as a result of police action",
]

years = ["q2_2022", "q2_2023", "q2_2024", "q2_2025", "q2_2026"]

# Data quality check: do our 17 add up to SAPS's own Full 17 total?
mine = df[df["crime"].isin(community_17)][years].sum()
sapss = df[df["code"] == "Full 17"][years].sum()
print("Our 17 crimes total:\n", mine)
print("SAPS Full 17 total:\n", sapss)
print("Match:", (mine == sapss).all())

# Keep individual offences only and label them
keep = df[df["crime"].isin(community_17 + police_action)].copy()
keep["crime_type"] = keep["crime"].apply(
    lambda c: "Community reported serious crime" if c in community_17
    else "Detected as a result of police action"
)
keep.to_csv("cleaned_crimes.csv", index=False)
print("\nSaved cleaned_crimes.csv with", len(keep), "rows")

print("\nTop 5 provinces (Jul-Sep 2026):")
print(keep.groupby("province")["q2_2026"].sum().sort_values(ascending=False).head(5))

print("\nTop 5 crimes (Jul-Sep 2026):")
print(keep.groupby("crime")["q2_2026"].sum().sort_values(ascending=False).head(5))

print("\nTop 5 KwaZulu-Natal stations (Jul-Sep 2026):")
kzn = keep[keep["province"] == "KwaZulu-Natal"]
print(kzn.groupby("station")["q2_2026"].sum().sort_values(ascending=False).head(5))
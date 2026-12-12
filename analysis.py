import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("cleaned_crimes.csv")
years = ["q2_2022", "q2_2023", "q2_2024", "q2_2025", "q2_2026"]
labels = ["2022", "2023", "2024", "2025", "2026"]

community = df[df["crime_type"] == "Community reported serious crime"]

# Chart 1: national trend, Jul-Sep, community reported serious crime
totals = community[years].sum()
plt.figure(figsize=(8, 5))
plt.plot(labels, totals.values, marker="o")
plt.title("Community-reported serious crime, Jul-Sep (South Africa)")
plt.ylabel("Recorded cases")
plt.grid(alpha=0.3)
plt.tight_layout()
plt.savefig("chart1_national_trend.png")
plt.close()

# Chart 2: provinces, Jul-Sep 2026
prov = community.groupby("province")["q2_2026"].sum().sort_values()
plt.figure(figsize=(8, 5))
prov.plot(kind="barh")
plt.title("Community-reported serious crime by province, Jul-Sep 2026")
plt.xlabel("Recorded cases")
plt.tight_layout()
plt.savefig("chart2_provinces.png")
plt.close()

# Chart 3: top 10 KZN stations
kzn = community[community["province"] == "KwaZulu-Natal"]
st = kzn.groupby("station")["q2_2026"].sum().sort_values().tail(10)
plt.figure(figsize=(8, 5))
st.plot(kind="barh")
plt.title("Top 10 KwaZulu-Natal stations, Jul-Sep 2026")
plt.xlabel("Recorded cases")
plt.tight_layout()
plt.savefig("chart3_kzn_stations.png")
plt.close()

# Change from 2022 to 2026
change = (totals["q2_2026"] - totals["q2_2022"]) / totals["q2_2022"] * 100
print(f"Change in community-reported serious crime, Jul-Sep 2022 to 2026: {change:.1f}%")
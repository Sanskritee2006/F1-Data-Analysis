import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path
# Load datasets
results = pd.read_csv("data/raw/results.csv")
races = pd.read_csv("data/raw/races.csv")

# Select race winners
winners = results[results["positionOrder"] == 1]

# Add race year to winner records
yearly_wins = winners.merge(
    races[["raceId", "year"]],
    on="raceId",
    how="left"
)

print(yearly_wins[["raceId", "year", "driverId", "constructorId"]].head())

wins_per_year = (
    yearly_wins.groupby("year")
    .size()
    .reset_index(name="total_wins")
)

print(wins_per_year)

Path("visualizations").mkdir(exist_ok=True)

plt.figure(figsize=(12, 6))

plt.plot(
    wins_per_year["year"],
    wins_per_year["total_wins"],
    marker="o",
    linewidth=2
)

plt.xlabel("Year")
plt.ylabel("Number of Race Wins")
plt.title("Number of F1 Race Wins Per Year")

plt.grid(True)
plt.tight_layout()

plt.savefig(
    "visualizations/yearly_race_wins.png",
    dpi=300,
    bbox_inches="tight"
)

plt.show()
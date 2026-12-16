import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path

# Load datasets
results = pd.read_csv("data/raw/results.csv")
races = pd.read_csv("data/raw/races.csv")
drivers = pd.read_csv("data/raw/drivers.csv")

# Select race winners
winners = results[results["positionOrder"] == 1]

# Add race year
yearly_wins = winners.merge(
    races[["raceId", "year"]],
    on="raceId",
    how="left"
)

driver_yearly_wins = (
    yearly_wins.groupby(["year", "driverId"])
    .size()
    .reset_index(name="wins")
)

print(driver_yearly_wins.head(10))

# Find maximum wins in each year
max_wins = driver_yearly_wins.groupby("year")["wins"].transform("max")#will add new series along with original

# Keep drivers whose wins equal the yearly maximum
yearly_top_drivers = driver_yearly_wins[
    driver_yearly_wins["wins"] == max_wins
]

print(yearly_top_drivers.head(15))

# Merge driver names
yearly_top_drivers = yearly_top_drivers.merge(
    drivers[["driverId", "forename", "surname"]],
    on="driverId",
    how="left"
)

# Create full driver name
yearly_top_drivers["driver_name"] = (
    yearly_top_drivers["forename"] + " " +
    yearly_top_drivers["surname"]
)

# Sort by year
yearly_top_drivers = yearly_top_drivers.sort_values("year")

print(
    yearly_top_drivers[
        ["year", "driver_name", "wins"]
    ].to_string(index=False)# shows dataframe without index
)

# Select the most recent 20 seasons in the data
recent_years = yearly_top_drivers[
    yearly_top_drivers["year"] >= 2007
].copy()

Path("visualizations").mkdir(exist_ok=True)

plt.figure(figsize=(12, 9))

plt.barh(
    recent_years["year"].astype(str) + " - " + recent_years["driver_name"],
    recent_years["wins"]
)

plt.xlabel("Race Wins")
plt.ylabel("Season - Driver")
plt.title("Most Successful F1 Drivers by Season (2007–2026)")

plt.gca().invert_yaxis()
plt.tight_layout()

plt.savefig(
    "visualizations/yearly_top_drivers.png",
    dpi=300,
    bbox_inches="tight"
)

plt.show()
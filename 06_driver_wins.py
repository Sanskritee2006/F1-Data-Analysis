import pandas as pd

# Load datasets
results = pd.read_csv("data/raw/results.csv")
drivers = pd.read_csv("data/raw/drivers.csv")

print(results.head())
print(drivers.head())

# Select only race winners
winners = results[results["positionOrder"] == 1]

print("Total race wins:", len(winners))

# Count wins for each driver
driver_wins = (
    winners.groupby("driverId")
    .size()
    .reset_index(name="total_wins")
)

print(driver_wins.head())

# Merge driver names
driver_wins = driver_wins.merge(
    drivers[["driverId", "forename", "surname"]],
    on="driverId",
    how="left"
)

# Combine first name and surname
driver_wins["driver_name"] = (
    driver_wins["forename"] + " " + driver_wins["surname"]
)

# Sort by total wins
top_10 = driver_wins.sort_values(
    by="total_wins",
    ascending=False
).head(10)

print(top_10[["driver_name", "total_wins"]])

import matplotlib.pyplot as plt

plt.figure(figsize=(10, 6))

plt.barh(
    top_10["driver_name"],
    top_10["total_wins"]
)
for index, value in enumerate(top_10["total_wins"]):
    plt.text(
        value + 1,
        index,
        str(value),
        va="center"
    )
plt.xlabel("Total Race Wins")
plt.ylabel("Driver")
plt.title("Top 10 F1 Drivers by Career Race Wins")

# Show the highest value at the top
plt.gca().invert_yaxis()

plt.tight_layout()
plt.savefig(
    "visualisations/top_10_driver_wins.png",
    dpi=300,
    bbox_inches="tight"
)
plt.show()
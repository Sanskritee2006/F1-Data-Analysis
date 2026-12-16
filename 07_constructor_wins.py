import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path

# Load datasets
results = pd.read_csv("data/raw/results.csv")
constructors = pd.read_csv("data/raw/constructors.csv")

print(results.head())
print(constructors.head())

# Select race-winning results
winners = results[results["positionOrder"] == 1]

print("Total race wins:", len(winners))
constructor_wins = (
    winners.groupby("constructorId")
    .size()
    .reset_index(name="total_wins")
)

print(constructor_wins.head())

# Merge constructor names
constructor_wins = constructor_wins.merge(
    constructors[["constructorId", "name"]],
    on="constructorId",
    how="left"
)

# Sort and select top 10
top_10_constructors = constructor_wins.sort_values(
    by="total_wins",
    ascending=False
).head(10)

print(top_10_constructors[["name", "total_wins"]])

# Create folder if it doesn't exist
Path("visualizations").mkdir(exist_ok=True)

plt.figure(figsize=(10, 6))

plt.barh(
    top_10_constructors["name"],
    top_10_constructors["total_wins"]
)

# Display values at the end of each bar
for index, value in enumerate(top_10_constructors["total_wins"]):
    plt.text(value + 1, index, str(value), va="center")

plt.xlabel("Total Race Wins")
plt.ylabel("Constructor")
plt.title("Top 10 F1 Constructors by Race Wins")

plt.gca().invert_yaxis()
plt.tight_layout()

plt.savefig(
    "visualizations/top_10_constructor_wins.png",
    dpi=300,
    bbox_inches="tight"
)
plt.show()
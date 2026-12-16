
import pandas as pd

lap_times = pd.read_csv("data/raw/lap_times.csv")

# Count occurrences of each race-driver-lap combination
counts = (
    lap_times
    .groupby(["raceId", "driverId", "lap"])
    .size()
)

# Combinations appearing more than once
repeated_groups = counts[counts > 1]

print("Total lap records:", len(lap_times))
print("Repeated combinations:", len(repeated_groups))
print("Rows involved in repetitions:", repeated_groups.sum())
print("Extra rows beyond the first occurrence:",
      (repeated_groups - 1).sum())

# Show how many groups have 2, 3, 4... records
print("\nOccurrences per repeated combination:")
print(repeated_groups.value_counts().sort_index())


# Get all rows belonging to repeated combinations
repeated_rows = lap_times[
    lap_times.duplicated(
        subset=["raceId", "driverId", "lap"],
        keep=False
    )
]

# Count distinct values in each column
print("\nUnique values in repeated records:")
print(
    repeated_rows
    .groupby(["raceId", "driverId", "lap"])
    .nunique()
    .max()
)


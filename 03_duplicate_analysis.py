import pandas as pd

# Load lap times dataset
lap_times = pd.read_csv(
    "data/raw/lap_times.csv",
    na_values=["\\N"]
)

# Count completely duplicated rows
print("Exact duplicate rows:", lap_times.duplicated().sum())

# Display duplicate records
duplicates = lap_times[
    lap_times.duplicated(keep=False)#all duplicate copies including first(by default keep=first leaves first row false
]

print("\nDuplicate records:")
print(duplicates.head(20))

# Check duplicate race-driver-lap combinations
print(
    "\nRepeated race-driver-lap combinations:",
    lap_times.duplicated(
        subset=["raceId", "driverId", "lap"]
    ).sum()
)

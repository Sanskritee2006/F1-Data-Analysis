
import pandas as pd

lap_times = pd.read_csv("data/raw/lap_times.csv")

# Find all repeated race-driver-lap combinations
repeated = lap_times[
    lap_times.duplicated(
        subset=["raceId", "driverId", "lap"],
        keep=False
    )
]

# Remove exact duplicates from this inspection
different_records = repeated.drop_duplicates()

# Sort for easier inspection
different_records = different_records.sort_values(
    by=["raceId", "driverId", "lap"]
)

print("Repeated combinations:", len(repeated))
print("\nRecords after removing exact duplicates:")
print(different_records.head(30))

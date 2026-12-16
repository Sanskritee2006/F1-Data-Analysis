import pandas as pd
from pathlib import Path

# Locate the raw data folder
data_path = Path("data/raw")

# Find all CSV files
csv_files = list(data_path.glob("*.csv"))

print("Total CSV files:", len(csv_files))
print("\nAvailable datasets:")

for file in csv_files:
    print(file.name)

# Explore each dataset
for file in csv_files:
    df = pd.read_csv(file)

    print("\n" + "=" * 50)
    print("Dataset:", file.name)
    print("Shape:", df.shape)
    print("Columns:", df.columns.tolist())
    print("\nFirst 5 rows:")
    print(df.head())

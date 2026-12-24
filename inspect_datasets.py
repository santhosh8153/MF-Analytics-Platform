
import pandas as pd
from pathlib import Path

data_folder = Path("data/raw")

for file in sorted(data_folder.glob("*.csv")):
    try:
        df = pd.read_csv(file)

        print("\n" + "=" * 65)
        print("FILE:", file.name)
        print("=" * 65)

        print("Rows:", len(df))
        print("Columns:", len(df.columns))

        print("\nColumn Names:")
        print(df.columns.tolist())

        print("\nData Types:")
        print(df.dtypes)

        print("\nMissing Values:")
        print(df.isnull().sum())

        print("\nDuplicate Rows:", df.duplicated().sum())

        print("\nFirst 3 Records:")
        print(df.head(3).to_string(index=False))

    except Exception as e:
        print(f"Error reading {file.name}: {e}")

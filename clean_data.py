import os
import pandas as pd
from datetime import datetime

# File paths
RAW_FILE = "data/raw/US_stocks_raw.csv"
CLEAN_FILE = "data/clean/US_stocks_clean.csv"
SUMMARY_FILE = "data/clean/cleaning_summary.txt"


def clean_with_pandas():
    # Ensure raw file exists
    if not os.path.exists(RAW_FILE):
        raise FileNotFoundError(f" {RAW_FILE} not found. Please place your raw dataset in 'data/raw/'.")

    # Ensure output directory exists
    os.makedirs(os.path.dirname(CLEAN_FILE), exist_ok=True)

    print(" Starting data cleaning process...")

    chunksize = 100_000
    first_chunk = True
    total_rows = 0
    total_duplicates = 0
    total_missing = 0

    for i, chunk in enumerate(pd.read_csv(RAW_FILE, chunksize=chunksize, low_memory=False)):
        print(f"\n Processing chunk {i+1} ({len(chunk):,} rows)...")

        # Drop duplicates
        dup_count = chunk.duplicated().sum()
        total_duplicates += dup_count
        chunk = chunk.drop_duplicates()

        # Handle missing values
        missing_count = chunk.isna().sum().sum()
        total_missing += missing_count
        for col in chunk.columns:
            if chunk[col].dtype == "object":
                chunk[col] = chunk[col].fillna("Unknown")
            else:
                chunk[col] = chunk[col].fillna(0)

        # Save cleaned chunk
        mode = "w" if first_chunk else "a"
        header = first_chunk
        chunk.to_csv(CLEAN_FILE, mode=mode, header=header, index=False)
        first_chunk = False

        total_rows += len(chunk)

    #  Cleaning finished
    print("\n Cleaning complete!")
    print(f"   • Final rows written: {total_rows:,}")
    print(f"   • Total duplicates removed: {total_duplicates:,}")
    print(f"   • Total missing values filled: {total_missing:,}")
    print(f"   • Cleaned file saved to: {CLEAN_FILE}")

    # Write summary report
    with open(SUMMARY_FILE, "w") as f:
        f.write(" DATA CLEANING SUMMARY\n")
        f.write(f"Date: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")
        f.write("-" * 40 + "\n")
        f.write(f"Final rows written      : {total_rows:,}\n")
        f.write(f"Total duplicates removed: {total_duplicates:,}\n")
        f.write(f"Total missing values filled: {total_missing:,}\n")
        f.write(f"Cleaned file            : {CLEAN_FILE}\n")

    print(f"\n Summary report saved to: {SUMMARY_FILE}")


if __name__ == "__main__":
    clean_with_pandas()

"""Clean the Ford GoBike trip data: python data_pipeline.py"""
from pathlib import Path

import pandas as pd

DATA_DIR = Path(__file__).resolve().parent / "data"
RAW_PATH = DATA_DIR / "fordgobike-tripdataFor201902.csv"
CLEAN_PATH = DATA_DIR / "cleaned_bike_data.csv"

RIDE_YEAR = 2019  # Ages are at the time of the ride, not today
MAX_AGE = 80      # The raw data has birth years that give ages above 100


def clean(trips):
    """Drop incomplete rows, add age and duration columns, and remove impossible ages."""
    trips = trips.dropna().copy()
    trips["age"] = (RIDE_YEAR - trips["member_birth_year"]).astype(int)
    trips["duration_min"] = trips["duration_sec"] / 60
    return trips[trips["age"] <= MAX_AGE].reset_index(drop=True)


if __name__ == "__main__":
    if not RAW_PATH.is_file():
        raise SystemExit(f"Dataset not found. Save it as {RAW_PATH} (see the README).")
    raw = pd.read_csv(RAW_PATH)
    cleaned = clean(raw)
    cleaned.to_csv(CLEAN_PATH, index=False)
    print(f"Kept {len(cleaned):,} of {len(raw):,} trips. Saved to {CLEAN_PATH}")

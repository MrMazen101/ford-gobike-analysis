"""Download and clean the Ford GoBike trip data: python data_pipeline.py"""
from pathlib import Path

import pandas as pd

SOURCE = "https://s3.amazonaws.com/fordgobike-data/201902-fordgobike-tripdata.csv.zip"  # 7 MB
CLEAN_PATH = Path(__file__).resolve().parent / "data" / "cleaned_bike_data.csv"

RIDE_YEAR = 2019  # Ages are at the time of the ride, not today
MAX_AGE = 80      # The raw data has birth years that give ages above 100


def clean(trips):
    """Drop incomplete rows, add age and duration columns, and remove impossible ages."""
    trips = trips.dropna().copy()
    trips["age"] = (RIDE_YEAR - trips["member_birth_year"]).astype(int)
    trips["duration_min"] = trips["duration_sec"] / 60
    return trips[trips["age"] <= MAX_AGE].reset_index(drop=True)


def prepare():
    """Download the trips, clean them and save the result. Return the raw and cleaned trips."""
    raw = pd.read_csv(SOURCE)
    cleaned = clean(raw)
    CLEAN_PATH.parent.mkdir(exist_ok=True)
    cleaned.to_csv(CLEAN_PATH, index=False)
    return raw, cleaned


if __name__ == "__main__":
    raw, cleaned = prepare()
    print(f"Kept {len(cleaned):,} of {len(raw):,} trips. Saved to {CLEAN_PATH}")

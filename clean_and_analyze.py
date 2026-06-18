"""
Cyclistic Bike-Share Analysis
------------------------------
Cleans raw trip-level data and produces the summary tables used to build
the Cyclistic Bike-Share Dashboard (Tableau Public) and the accompanying
stakeholder presentation.

Input : 2020_Q1.csv (raw historical trip data, Divvy/Cyclistic format)
Output: cleaned_trips.csv + summary CSVs in /data

Author: Jimie Enobong Idiong
Tools used in the full pipeline: Google BigQuery (SQL), Python, Tableau Public
This script reproduces the cleaning/aggregation logic in Python for portfolio
and reproducibility purposes.
"""

import pandas as pd

RAW_PATH = "2020_Q1.csv"
OUT_DIR = "data"

# ---------------------------------------------------------------------
# 1. LOAD
# ---------------------------------------------------------------------
df = pd.read_csv(RAW_PATH)
print(f"Loaded {len(df):,} raw rows.")

# ---------------------------------------------------------------------
# 2. CLEAN
# ---------------------------------------------------------------------
# Parse timestamps
df["start_time"] = pd.to_datetime(df["start_time"])
df["end_time"] = pd.to_datetime(df["end_time"])

# Derive ride length (minutes) and day of week
df["ride_length_min"] = (df["end_time"] - df["start_time"]).dt.total_seconds() / 60
df["day_of_week"] = df["start_time"].dt.day_name()

# Drop rows with missing station data (e.g. canceled/quality-check rides)
before = len(df)
df = df.dropna(subset=["to_station_id", "to_station_name"])
print(f"Dropped {before - len(df):,} rows with missing destination station.")

# Remove invalid ride durations:
#   - <= 0 minutes  -> likely false starts / system test rides
#   - > 24 hours     -> likely bikes not properly docked (data error,
#                       consistent with dashboard's stated 24 hr max ride length)
before = len(df)
df = df[(df["ride_length_min"] > 0) & (df["ride_length_min"] <= 1440)]
print(f"Dropped {before - len(df):,} rows with invalid ride duration.")

df.to_csv(f"{OUT_DIR}/cleaned_trips.csv", index=False)
print(f"Final cleaned dataset: {len(df):,} rows.\n")

# ---------------------------------------------------------------------
# 3. SUMMARY TABLES (mirrors the Tableau dashboard's views)
# ---------------------------------------------------------------------
day_order = ["Sunday", "Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday"]

# 3a. Total rides & avg ride length by rider type
by_type = df.groupby("user_type").agg(
    total_rides=("trip_id", "count"),
    avg_ride_length_min=("ride_length_min", "mean")
).round(2)
by_type.to_csv(f"{OUT_DIR}/summary_by_rider_type.csv")
print("By rider type:\n", by_type, "\n")

# 3b. Total rides by day of week
by_day = (
    df["day_of_week"].value_counts()
    .reindex(day_order)
    .rename("total_rides")
)
by_day.to_csv(f"{OUT_DIR}/summary_by_day.csv")
print("By day of week:\n", by_day, "\n")

# 3c. Rides by rider type AND day of week
by_type_day = (
    df.groupby(["day_of_week", "user_type"])["trip_id"].count()
    .unstack()
    .reindex(day_order)
)
by_type_day.to_csv(f"{OUT_DIR}/summary_by_type_and_day.csv")
print("By rider type & day:\n", by_type_day, "\n")

# 3d. Avg ride length by rider type AND day of week
avg_by_type_day = (
    df.groupby(["day_of_week", "user_type"])["ride_length_min"].mean()
    .unstack()
    .round(2)
    .reindex(day_order)
)
avg_by_type_day.to_csv(f"{OUT_DIR}/summary_avg_length_by_type_and_day.csv")
print("Avg ride length by rider type & day:\n", avg_by_type_day, "\n")

# ---------------------------------------------------------------------
# 4. KEY METRICS (printed for quick reference / README)
# ---------------------------------------------------------------------
member_share = by_type.loc["member", "total_rides"] / by_type["total_rides"].sum()
print(f"Member share of total rides: {member_share:.1%}")
print(f"Casual avg ride length is "
      f"{by_type.loc['casual','avg_ride_length_min'] / by_type.loc['member','avg_ride_length_min']:.1f}x "
      f"longer than member avg.")

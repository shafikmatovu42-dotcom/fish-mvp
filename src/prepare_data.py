
from pathlib import Path
import pandas as pd

# Locate the project directory
PROJECT_ROOT = Path(__file__).resolve().parent.parent

# Locate the CSV file
DATA_PATH = PROJECT_ROOT / "data" / "raw" / "fish_pond.csv"

# Load the dataset
df = pd.read_csv(DATA_PATH)

print("\n========== DATASET INFORMATION ==========")

# 1. Display dataset dimensions
print(f"\nTotal records: {len(df)}")
print(f"Total columns: {len(df.columns)}")

# 2. Display column names
print("\nColumns:")
print(df.columns.tolist())

# 3. Convert timestamp into datetime format
df["timestamp"] = pd.to_datetime(df["timestamp"])

# 4. Arrange records chronologically
df = df.sort_values("timestamp").reset_index(drop=True)

# 5. Check for missing values
print("\nMissing values:")
print(df.isnull().sum())

# 6. Check hourly intervals
time_difference = df["timestamp"].diff().dropna()

print("\nTimestamp intervals:")
print(time_difference.value_counts())

# 7. Check duplicate timestamps
print(f"\nDuplicate timestamps: {df['timestamp'].duplicated().sum()}")

# 8. Display first five records
print("\nFirst five records:")
print(df.head())

# 9. Display last five records
print("\nLast five records:")
print(df.tail())

print("\n========== INSPECTION COMPLETE ==========")


# ==========================================
# CREATE SLIDING WINDOWS
# ==========================================

INPUT_WINDOW = 5
HORIZONS = range(1, 7)

# Historical input features: 4 measurements + 4 cyclical time features
input_features = [
    "water_level_m",
    "temperature_c",
    "dissolved_oxygen_mg_l",
    "ph",
    "hour_sin",
    "hour_cos",
    "day_of_year_sin",
    "day_of_year_cos"
]

# Values the model must predict
target_features = [
    "water_level_m",
    "temperature_c",
    "dissolved_oxygen_mg_l",
    "ph"
]

X_history = []
X_horizon = []
X_future_time = []
y = []
target_timestamps = []

for end_index in range(INPUT_WINDOW - 1, len(df)):

    # Five historical observations                      
    start_index = end_index - INPUT_WINDOW + 1

    history = df.iloc[start_index:end_index + 1][
        input_features
    ].values

    # Generate an example for each prediction horizon
    for horizon in HORIZONS:

        target_index = end_index + horizon

        # Stop if the future target is outside the dataset
        if target_index >= len(df):
            continue

        future_row = df.iloc[target_index]

        X_history.append(history)
        X_horizon.append([horizon])

        X_future_time.append(
            future_row[
                ["hour_sin", "hour_cos",
                 "day_of_year_sin", "day_of_year_cos"]
            ].values
        )

        y.append(future_row[target_features].values)
        target_timestamps.append(future_row["timestamp"])


# Convert lists into arrays
import numpy as np

X_history = np.array(X_history)
X_horizon = np.array(X_horizon)
X_future_time = np.array(X_future_time)
y = np.array(y)
target_timestamps = np.array(target_timestamps)

print("\n========== SLIDING WINDOW RESULTS ==========")
print("Historical inputs:", X_history.shape)
print("Prediction horizons:", X_horizon.shape)
print("Future time features:", X_future_time.shape)
print("Targets:", y.shape)
print("Target timestamps:", target_timestamps.shape)



import pandas as pd
from pathlib import Path

# Find the project dataset
project_folder = Path(__file__).resolve().parent.parent
file_path = project_folder / "data" / "traffic_sample.csv"

# Read traffic data
df = pd.read_csv(file_path)

# Classify traffic using average vehicle speed
def classify_traffic(speed):
    if speed < 20:
        return "High"
    elif speed < 40:
        return "Medium"
    else:
        return "Low"

df["congestion_level"] = df["avg_speed_kmph"].apply(
    classify_traffic
)

# Display results
print("\n===== SMART CITY TRAFFIC ANALYTICS =====")

print("\nTraffic Dataset:")
print(df.to_string(index=False))

print("\nAverage Vehicles by Location:")
print(df.groupby("location")["vehicle_count"].mean())

print("\nCongestion Summary:")
print(df["congestion_level"].value_counts())

print("\nAnalysis completed successfully!")

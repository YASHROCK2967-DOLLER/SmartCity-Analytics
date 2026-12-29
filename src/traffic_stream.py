
import pandas as pd
import time
from pathlib import Path
from datetime import datetime

# Find the traffic dataset
project_folder = Path(__file__).resolve().parent.parent
file_path = project_folder / "data" / "traffic_sample.csv"

# Load historical sample data
df = pd.read_csv(file_path)

print("\n===== SMART CITY SIMULATED STREAMING =====")
print("Starting traffic data stream...\n")

# Send records one by one
for index, row in df.iterrows():

    event = {
        "timestamp": row["timestamp"],
        "location": row["location"],
        "vehicle_count": row["vehicle_count"],
        "avg_speed_kmph": row["avg_speed_kmph"],
        "weather": row["weather"]
    }

    print("New Traffic Event:", event)

    # Wait five seconds before next event
    time.sleep(5)

print("\nTraffic streaming completed!")

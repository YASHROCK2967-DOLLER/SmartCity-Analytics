
import pandas as pd
import time
import csv
from pathlib import Path

# Project paths
project_folder = Path(__file__).resolve().parent.parent
input_file = project_folder / "data" / "traffic_sample.csv"
output_file = project_folder / "data" / "processed_traffic.csv"

# Load sample traffic data
df = pd.read_csv(input_file)

# Classify congestion
def classify_traffic(speed):
    if speed < 20:
        return "High"
    elif speed < 40:
        return "Medium"
    else:
        return "Low"

# Create output file
with open(output_file, "w", newline="") as file:
    writer = csv.writer(file)
    writer.writerow([
        "timestamp",
        "location",
        "vehicle_count",
        "avg_speed_kmph",
        "weather",
        "congestion_level"
    ])

    print("\n===== SMART CITY STREAM PROCESSOR =====")

    # Process each incoming record
    for _, row in df.iterrows():

        congestion = classify_traffic(row["avg_speed_kmph"])

        writer.writerow([
            row["timestamp"],
            row["location"],
            row["vehicle_count"],
            row["avg_speed_kmph"],
            row["weather"],
            congestion
        ])

        print(
            f"Location: {row['location']} | "
            f"Vehicles: {row['vehicle_count']} | "
            f"Speed: {row['avg_speed_kmph']} km/h | "
            f"Congestion: {congestion}"
        )

        file.flush()
        time.sleep(2)

print("\nAll records processed and saved successfully!")

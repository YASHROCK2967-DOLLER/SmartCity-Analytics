
import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path

# Load traffic dataset
project_folder = Path(__file__).resolve().parent.parent
file_path = project_folder / "data" / "traffic_sample.csv"

df = pd.read_csv(file_path)

# Calculate average vehicle count by location
vehicle_data = df.groupby("location")["vehicle_count"].mean()

# Calculate average speed by location
speed_data = df.groupby("location")["avg_speed_kmph"].mean()

# Count congestion levels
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

congestion_data = df["congestion_level"].value_counts()

# Create three graphs
fig, axes = plt.subplots(1, 3, figsize=(15, 5))

vehicle_data.plot(kind="bar", ax=axes[0], title="Average Vehicles")
axes[0].set_ylabel("Vehicle Count")
axes[0].set_xlabel("Location")

speed_data.plot(kind="bar", ax=axes[1], title="Average Speed")
axes[1].set_ylabel("Speed (km/h)")
axes[1].set_xlabel("Location")

congestion_data.reindex(["Low", "Medium", "High"]).plot(
    kind="bar", ax=axes[2], title="Congestion Levels"
)
axes[2].set_ylabel("Number of Records")

plt.suptitle("Smart City Traffic Analytics")
plt.tight_layout()
plt.show()

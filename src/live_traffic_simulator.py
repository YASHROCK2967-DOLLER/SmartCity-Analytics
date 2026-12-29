
import pandas as pd
import joblib
import random
import time

from pathlib import Path
from datetime import datetime

# Project paths
BASE_DIR = Path(__file__).resolve().parent.parent

MODEL_PATH = BASE_DIR / "models" / "traffic_model.pkl"
ENCODER_PATH = BASE_DIR / "models" / "weather_encoder.pkl"
OUTPUT_FILE = BASE_DIR / "data" / "live_traffic_predictions.csv"

# Load trained Machine Learning model
model = joblib.load(MODEL_PATH)
encoder = joblib.load(ENCODER_PATH)

# Illustrative demo locations
locations = ["Kukatpally", "Miyapur", "Ameerpet"]
weather_conditions = ["Clear", "Cloudy", "Rainy"]

print("===== SMART CITY LIVE TRAFFIC SIMULATOR =====")
print("Starting simulated traffic stream...")
print("Press CTRL + C to stop.\n")

try:
    while True:

        # Generate sample traffic information
        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        location = random.choice(locations)
        vehicle_count = random.randint(100, 1200)
        avg_speed = random.randint(5, 70)
        weather = random.choice(weather_conditions)

        # Encode weather
        weather_encoded = encoder.transform([weather])[0]

        # Prepare input for ML model
        input_data = pd.DataFrame([{
            "vehicle_count": vehicle_count,
            "avg_speed_kmph": avg_speed,
            "weather": weather_encoded
        }])

        # Predict congestion
        prediction = model.predict(input_data)[0]

        # Create traffic record
        record = {
            "timestamp": timestamp,
            "location": location,
            "vehicle_count": vehicle_count,
            "avg_speed_kmph": avg_speed,
            "weather": weather,
            "predicted_congestion": prediction
        }

        # Save record to CSV
        df = pd.DataFrame([record])

        df.to_csv(
            OUTPUT_FILE,
            mode="a",
            header=not OUTPUT_FILE.exists(),
            index=False
        )

        # Display result
        print("--------------------------------")
        print("Time:", timestamp)
        print("Location:", location)
        print("Vehicles:", vehicle_count)
        print("Speed:", avg_speed, "km/h")
        print("Weather:", weather)
        print("Predicted Congestion:", prediction)

        # Wait 5 seconds
        time.sleep(5)

except KeyboardInterrupt:
    print("\nTraffic simulation stopped.")

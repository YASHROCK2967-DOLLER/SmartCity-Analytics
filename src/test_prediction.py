
import joblib
import pandas as pd
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent

# Load trained model and weather encoder
model = joblib.load(BASE_DIR / "models" / "traffic_model.pkl")
encoder = joblib.load(BASE_DIR / "models" / "weather_encoder.pkl")

# Test traffic information
vehicle_count = 850
avg_speed = 18
weather = "Rainy"

# Convert weather into a number
weather_encoded = encoder.transform([weather])[0]

# Prepare input using the original column names
input_data = pd.DataFrame([{
    "vehicle_count": vehicle_count,
    "avg_speed_kmph": avg_speed,
    "weather": weather_encoded
}])

# Predict congestion
prediction = model.predict(input_data)[0]

print("===== SMART CITY TRAFFIC PREDICTION =====")
print("Vehicle Count:", vehicle_count)
print("Average Speed:", avg_speed, "km/h")
print("Weather:", weather)
print("Predicted Congestion:", prediction)

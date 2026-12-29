
import pandas as pd
import joblib
import time
from pathlib import Path

# Find the main project folder
project_folder = Path(__file__).resolve().parent.parent

# Load traffic data
data_file = project_folder / "data" / "traffic_sample.csv"
df = pd.read_csv(data_file)

# Load saved machine learning model
model_folder = project_folder / "models"

model = joblib.load(model_folder / "traffic_model.pkl")
weather_encoder = joblib.load(model_folder / "weather_encoder.pkl")

# Process each traffic event
results = []

print("\n===== ML TRAFFIC STREAM PROCESSOR =====")

for index, row in df.iterrows():

    weather_encoded = weather_encoder.transform([row["weather"]])[0]

    input_data = pd.DataFrame([{
        "vehicle_count": row["vehicle_count"],
        "avg_speed_kmph": row["avg_speed_kmph"],
        "weather": weather_encoded
    }])

    prediction = model.predict(input_data)[0]

    print("\nTraffic Event:", index + 1)
    print("Location:", row["location"])
    print("Vehicles:", row["vehicle_count"])
    print("Average Speed:", row["avg_speed_kmph"], "km/h")
    print("Weather:", row["weather"])
    print("ML Predicted Congestion:", prediction)

    results.append({
        "timestamp": row["timestamp"],
        "location": row["location"],
        "vehicle_count": row["vehicle_count"],
        "avg_speed_kmph": row["avg_speed_kmph"],
        "weather": row["weather"],
        "predicted_congestion": prediction
    })

    time.sleep(2)

# Save predictions
output_file = project_folder / "data" / "ml_traffic_predictions.csv"

pd.DataFrame(results).to_csv(output_file, index=False)

print("\nML traffic processing completed!")
print("Predictions saved to:", output_file)

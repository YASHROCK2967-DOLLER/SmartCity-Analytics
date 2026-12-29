
import pandas as pd
import joblib
import random
import time

from pathlib import Path
from datetime import datetime
from google.cloud import bigquery

# Project configuration
BASE_DIR = Path(__file__).resolve().parent.parent

PROJECT_ID = "smartcity-analytics-519208"
TABLE_ID = (
    "smartcity-analytics-519208."
    "smartcity_data.traffic_predictions"
)

MODEL_PATH = BASE_DIR / "models" / "traffic_model.pkl"
ENCODER_PATH = BASE_DIR / "models" / "weather_encoder.pkl"

# Load trained model
model = joblib.load(MODEL_PATH)
encoder = joblib.load(ENCODER_PATH)

# Connect to BigQuery
client = bigquery.Client(project=PROJECT_ID)

# Get existing table schema
table = client.get_table(TABLE_ID)

locations = ["Kukatpally", "Miyapur", "Ameerpet"]
weather_conditions = ["Clear", "Cloudy", "Rainy"]

records = []

def upload_batch():
    global records

    if not records:
        return

    df = pd.DataFrame(records)

    # Convert timestamp to datetime
    df["timestamp"] = pd.to_datetime(df["timestamp"])

    job_config = bigquery.LoadJobConfig(
        schema=table.schema,
        write_disposition="WRITE_APPEND"
    )

    job = client.load_table_from_dataframe(
        df,
        TABLE_ID,
        job_config=job_config
    )

    job.result()

    print(f"\nSUCCESS: Uploaded {len(records)} records to BigQuery!")

    records.clear()


print("===== BIGQUERY MICRO-BATCH TRAFFIC STREAM =====")
print("Connected to BigQuery.")
print("Uploading every 5 records.")
print("Press CTRL + C to stop.\n")

try:
    while True:

        timestamp = datetime.now().strftime(
            "%Y-%m-%d %H:%M:%S"
        )

        location = random.choice(locations)
        vehicle_count = random.randint(100, 1200)
        avg_speed = random.randint(5, 70)
        weather = random.choice(weather_conditions)

        weather_encoded = encoder.transform([weather])[0]

        input_data = pd.DataFrame([{
            "vehicle_count": vehicle_count,
            "avg_speed_kmph": avg_speed,
            "weather": weather_encoded
        }])

        prediction = model.predict(input_data)[0]

        record = {
            "timestamp": timestamp,
            "location": location,
            "vehicle_count": vehicle_count,
            "avg_speed_kmph": avg_speed,
            "weather": weather,
            "predicted_congestion": prediction
        }

        records.append(record)

        print(
            timestamp,
            "|", location,
            "| Vehicles:", vehicle_count,
            "| Speed:", avg_speed,
            "| Prediction:", prediction,
            "| Batch:", len(records), "/ 5"
        )

        if len(records) >= 5:
            upload_batch()

        time.sleep(5)

except KeyboardInterrupt:
    print("\nStopping traffic simulation...")

    if records:
        print("Uploading remaining records...")
        upload_batch()

finally:
    client.close()
    print("BigQuery connection closed.")

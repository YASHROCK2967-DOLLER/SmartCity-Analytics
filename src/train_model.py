
import pandas as pd
import joblib

from pathlib import Path
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import LabelEncoder
from sklearn.metrics import (
    accuracy_score,
    classification_report,
    confusion_matrix
)

# Project paths
BASE_DIR = Path(__file__).resolve().parent.parent

DATA_FILE = BASE_DIR / "data" / "traffic_training.csv"
MODEL_DIR = BASE_DIR / "models"

MODEL_DIR.mkdir(exist_ok=True)

# Load training data
df = pd.read_csv(DATA_FILE)

print("===== SMART CITY ML MODEL TRAINING =====")
print("Total training records:", len(df))

# Prepare input and output
X = df[["vehicle_count", "avg_speed_kmph", "weather"]].copy()
y = df["congestion_level"]

# Encode weather
encoder = LabelEncoder()
X["weather"] = encoder.fit_transform(X["weather"])

# Split data into training and testing
X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.25,
    random_state=42,
    stratify=y
)

# Train Random Forest model
model = RandomForestClassifier(
    n_estimators=100,
    random_state=42,
    class_weight="balanced"
)

model.fit(X_train, y_train)

# Evaluate model
predictions = model.predict(X_test)

accuracy = accuracy_score(y_test, predictions)

print("\nModel Accuracy:", round(accuracy * 100, 2), "%")

print("\nClassification Report:")
print(classification_report(y_test, predictions, zero_division=0))

print("\nConfusion Matrix:")
print(confusion_matrix(y_test, predictions))

# Save model and encoder
joblib.dump(model, MODEL_DIR / "traffic_model.pkl")
joblib.dump(encoder, MODEL_DIR / "weather_encoder.pkl")

print("\nModel saved successfully!")
print("Model location:", MODEL_DIR)

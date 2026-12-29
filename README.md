# 🚦 SmartCity Analytics
### Cloud-Based Real-Time Smart City Analytics and Traffic Congestion Prediction Using Big Data and Machine Learning

## 📌 Project Overview

SmartCity Analytics is a cloud-based traffic analytics prototype designed to monitor traffic patterns, predict congestion levels using Machine Learning, and visualize traffic information through an interactive dashboard.

The project demonstrates how Big Data technologies, Cloud Computing, and Machine Learning can support smarter urban traffic management.

## 🎯 Objectives

- Analyze traffic data from different locations.
- Predict traffic congestion levels using Machine Learning.
- Store and analyze traffic prediction records using Google BigQuery.
- Display traffic information through an interactive dashboard.
- Visualize locations and routes on a Hyderabad traffic map.
- Generate alerts for different congestion levels.

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Core programming |
| Pandas & NumPy | Data processing |
| Scikit-learn | Machine Learning |
| Random Forest | Congestion prediction |
| Google BigQuery | Cloud data storage and analysis |
| Streamlit | Interactive dashboard |
| Folium | Interactive traffic map |
| OpenStreetMap / OSRM | Route visualization and estimates |
| Matplotlib | Data visualization |

## ✨ Key Features

1. Traffic Data Analysis
2. Machine Learning-Based Congestion Prediction
3. Simulated Traffic Data Streaming
4. Google BigQuery Cloud Integration
5. Interactive Hyderabad Traffic Map
6. Route Distance and Estimated Travel Time
7. Traffic Congestion Alerts
8. Interactive Prediction Interface
9. Automatic Dashboard Refresh
10. CSV Report Download

## 🏗️ System Architecture

```text
Traffic Sample Data
        ↓
Python Data Processing
        ↓
Machine Learning Model
        ↓
Congestion Prediction
        ↓
Google BigQuery
        ↓
Streamlit Dashboard
        ↓
Traffic Map, Alerts & Analytics
```

## 📍 Demonstration Locations

- Kukatpally
- Miyapur
- Ameerpet

## 🤖 Machine Learning Model

The project uses a Random Forest Classifier to predict traffic congestion levels.

**Input Features:**
- Vehicle Count
- Average Speed
- Weather Conditions

**Prediction Classes:**
- Low Congestion
- Medium Congestion
- High Congestion

## ☁️ Cloud Integration

Google BigQuery is used to store and analyze traffic prediction records.

The prototype demonstrates micro-batch data uploads to BigQuery and cloud-based SQL analytics.

## 📊 Dashboard

The Streamlit dashboard provides:
- Latest traffic information
- Congestion distribution
- Vehicle count analysis
- Average speed monitoring
- Congestion alerts
- Interactive location map
- Route estimates
- Machine learning predictions

## ⚙️ How to Run the Project

### 1. Clone the repository

```bash
git clone https://github.com/YASHROCK2967-DOLLER/SmartCity-Analytics.git
```

### 2. Open the project folder

```bash
cd SmartCity-Analytics
```

### 3. Create a virtual environment

```bash
python -m venv .venv
```

### 4. Activate the environment (Windows)

```powershell
.venv\Scripts\activate
```

### 5. Install dependencies

```bash
pip install pandas numpy matplotlib scikit-learn joblib streamlit google-cloud-bigquery db-dtypes streamlit-autorefresh folium streamlit-folium requests
```

### 6. Configure Google Cloud authentication

Configure Google Cloud Application Default Credentials and ensure the account has access to the BigQuery project.

### 7. Run the dashboard

```bash
python -m streamlit run dashboard/app.py
```

## ⚠️ Project Limitations

- This is an academic prototype using simulated traffic records, not a live Hyderabad traffic sensor feed.
- Sample training data is illustrative and does not represent actual traffic measurements.
- Machine Learning results require validation using larger, real-world traffic datasets.
- Route distances and estimated times use road-network routing data and are not live congestion-aware predictions.
- Real-world deployment would require authorized traffic data sources, privacy safeguards, and further testing.

## 🔮 Future Enhancements

- Integration with authorized real-time traffic APIs.
- Traffic camera and IoT sensor integration.
- Larger real-world traffic datasets.
- Improved Machine Learning models.
- Advanced congestion forecasting.
- Deployment on a cloud hosting platform.

## 👨‍💻 Project Information

**Project:** SmartCity Analytics  
**Domain:** Cloud Computing, Big Data Analytics and Machine Learning  
**Platform:** Python and Google Cloud  
**Project Type:** Academic Prototype

---

*Building smarter cities through data-driven traffic analytics.*

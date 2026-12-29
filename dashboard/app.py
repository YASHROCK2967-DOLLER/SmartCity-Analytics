
import joblib
from pathlib import Path
from streamlit_autorefresh import st_autorefresh
import streamlit as st
import pandas as pd
import folium
import requests
from streamlit_folium import st_folium
from google.cloud import bigquery


# =====================================
# DASHBOARD CONFIGURATION
# =====================================

st.set_page_config(
    page_title="Smart City Analytics",
    page_icon="🚦",
    layout="wide"
)

PROJECT_ID = "smartcity-analytics-519208"

TABLE_ID = (
    "smartcity-analytics-519208."
    "smartcity_data.traffic_predictions"
)

BASE_DIR = Path(__file__).resolve().parent.parent


# =====================================
# BIGQUERY CONNECTION
# =====================================

@st.cache_data(ttl=20)
def load_bigquery_data():

    client = bigquery.Client(project=PROJECT_ID)

    query = f"""
        SELECT *
        FROM `{TABLE_ID}`
        ORDER BY timestamp
    """

    return client.query(query).to_dataframe()


# =====================================
# LOAD DASHBOARD DATA
# =====================================

st.title("🚦 Smart City Traffic Analytics")

st.write(
    "Cloud-Based Traffic Monitoring and "
    "Congestion Prediction"
)

try:

    df = load_bigquery_data()

    if df.empty:
        st.warning("No traffic records found in BigQuery.")
        st.stop()

    st.success(
        "Connected to Google BigQuery successfully!"
    )

    df["timestamp"] = pd.to_datetime(
        df["timestamp"],
        errors="coerce"
    )

    # =====================================
    # LIVE TRAFFIC MONITORING
    # =====================================

    st.divider()
    st.header("🚦 Live Traffic Monitoring")

    latest_df = (
        df.dropna(subset=["timestamp"])
        .sort_values("timestamp")
        .drop_duplicates(
            subset=["location"],
            keep="last"
        )
    )

    st.write(
        "Latest traffic status for each location:"
    )

    columns = st.columns(max(1, len(latest_df)))

    for column, (_, row) in zip(
        columns,
        latest_df.iterrows()
    ):

        with column:

            st.subheader(
                f"📍 {row['location']}"
            )

            st.metric(
                "Vehicle Count",
                int(row["vehicle_count"])
            )

            st.metric(
                "Average Speed",
                f"{row['avg_speed_kmph']} km/h"
            )

            congestion = row["predicted_congestion"]

            if congestion == "High":
                st.error("🔴 High Congestion")

            elif congestion == "Medium":
                st.warning("🟡 Medium Congestion")

            else:
                st.success("🟢 Low Congestion")

            st.caption(
                f"Last updated: {row['timestamp']}"
            )
            
            
    # =====================================
    # INTERACTIVE HYDERABAD TRAFFIC MAP
    # =====================================

    st.divider()
    st.header("🗺️ Interactive Hyderabad Traffic Map")

    # Approximate coordinates of demonstration locations
    location_coordinates = {
        "Kukatpally": (17.4849, 78.4138),
        "Miyapur": (17.4968, 78.3560),
        "Ameerpet": (17.4375, 78.4483)
    }
    
        # Route selection
    st.subheader("🛣️ Select Your Traffic Route")

    route_locations = list(location_coordinates.keys())

    col1, col2 = st.columns(2)

    with col1:
        start_location = st.selectbox(
            "Starting Location",
            route_locations,
            index=0
        )

    with col2:
        destination = st.selectbox(
            "Destination",
            route_locations,
            index=1
        )

    # Calculate route using OSRM
    route_url = (
        f"https://router.project-osrm.org/route/v1/driving/"
        f"{location_coordinates[start_location][1]},"
        f"{location_coordinates[start_location][0]};"
        f"{location_coordinates[destination][1]},"
        f"{location_coordinates[destination][0]}"
        f"?overview=full&geometries=geojson"
    )

    route_response = requests.get(route_url, timeout=15)

    route_data = route_response.json()

    if start_location == destination:

        st.warning("Please select two different locations.")

    elif route_data.get("code") == "Ok":

        route = route_data["routes"][0]

        distance_km = route["distance"] / 1000
        duration_min = route["duration"] / 60

        st.success(
            f"Route: {start_location} → {destination}"
        )

        col1, col2 = st.columns(2)

        col1.metric(
            "Route Distance",
            f"{distance_km:.2f} km"
        )

        col2.metric(
            "Estimated Travel Time",
            f"{duration_min:.0f} minutes"
        )

    else:

        st.error("Unable to calculate this route.")
        
    traffic_map = folium.Map(
        location=[17.44, 78.39],
        zoom_start=11,
        tiles="OpenStreetMap"
    )

    for _, row in latest_df.iterrows():

        location = row["location"]

        if location in location_coordinates:

            congestion = row["predicted_congestion"]

            color = {
                "High": "red",
                "Medium": "orange",
                "Low": "green"
            }.get(congestion, "blue")

            folium.Marker(
                location=location_coordinates[location],
                tooltip=location,
                popup=(
                    f"Location: {location}<br>"
                    f"Vehicles: {row['vehicle_count']}<br>"
                    f"Speed: {row['avg_speed_kmph']} km/h<br>"
                    f"Congestion: {congestion}"
                ),
                icon=folium.Icon(color=color)
            ).add_to(traffic_map)

    # Draw selected road route on the map
    if (
        start_location != destination
        and route_data.get("code") == "Ok"
    ):

        route_coordinates = (
            route_data["routes"][0]["geometry"]["coordinates"]
        )

        route_points = [
            (latitude, longitude)
            for longitude, latitude in route_coordinates
        ]

        folium.PolyLine(
            locations=route_points,
            color="blue",
            weight=6,
            opacity=0.8,
            tooltip=f"{start_location} to {destination}"
        ).add_to(traffic_map)
        
    st_folium(
        traffic_map,
        width=None,
        height=500
    )


    # =====================================
    # TRAFFIC CONGESTION ALERT SYSTEM
    # =====================================

    st.divider()
    st.header("🚨 Traffic Congestion Alerts")

    high_alerts = latest_df[
        latest_df["predicted_congestion"] == "High"
    ]

    medium_alerts = latest_df[
        latest_df["predicted_congestion"] == "Medium"
    ]

    low_alerts = latest_df[
        latest_df["predicted_congestion"] == "Low"
    ]

    if not high_alerts.empty:

        st.error(
            "🔴 CRITICAL: High congestion detected!"
        )

        for _, row in high_alerts.iterrows():

            st.write(
                f"📍 {row['location']} — "
                f"{row['vehicle_count']} vehicles, "
                f"{row['avg_speed_kmph']} km/h"
            )

    if not medium_alerts.empty:

        st.warning(
            "🟡 WARNING: Moderate congestion detected."
        )

        for _, row in medium_alerts.iterrows():

            st.write(
                f"📍 {row['location']} — "
                f"{row['vehicle_count']} vehicles, "
                f"{row['avg_speed_kmph']} km/h"
            )

    if not low_alerts.empty:

        st.success(
            f"🟢 Normal traffic in "
            f"{len(low_alerts)} location(s)."
        )

    if (
        high_alerts.empty
        and medium_alerts.empty
        and low_alerts.empty
    ):

        st.info("No traffic alert data available.")

    # =====================================
    # LOCATION FILTER
    # =====================================

    st.divider()
    st.subheader("📍 Filter Traffic by Location")

    locations = (
        ["All Locations"]
        + sorted(df["location"].unique().tolist())
    )

    selected_location = st.sidebar.selectbox(
        "Select Location",
        locations
    )

    if selected_location == "All Locations":

        filtered_df = df.copy()

    else:

        filtered_df = df[
            df["location"] == selected_location
        ].copy()

    # =====================================
    # DASHBOARD METRICS
    # =====================================

    total_vehicles = (
        filtered_df["vehicle_count"].sum()
    )

    average_speed = (
        filtered_df["avg_speed_kmph"].mean()
    )

    high_congestion = (
        filtered_df["predicted_congestion"] == "High"
    ).sum()

    col1, col2, col3 = st.columns(3)

    col1.metric(
        "Total Vehicles",
        f"{total_vehicles:,}"
    )

    col2.metric(
        "Average Speed",
        f"{average_speed:.1f} km/h"
    )

    col3.metric(
        "High Congestion Events",
        high_congestion
    )

    # =====================================
    # CONGESTION DISTRIBUTION
    # =====================================

    st.divider()
    st.subheader("Congestion Level Distribution")

    congestion_counts = (
        filtered_df["predicted_congestion"]
        .value_counts()
        .reindex(
            ["Low", "Medium", "High"],
            fill_value=0
        )
    )

    st.bar_chart(congestion_counts)

    # =====================================
    # VEHICLE COUNT BY LOCATION
    # =====================================

    st.subheader("Vehicle Count by Location")

    vehicle_counts = (
        filtered_df.groupby("location")[
            "vehicle_count"
        ].sum()
    )

    st.bar_chart(vehicle_counts)

    # =====================================
    # TRAFFIC SPEED TREND
    # =====================================

    st.subheader("Average Traffic Speed Over Time")

    speed_trend = (
        filtered_df.groupby("timestamp")[
            "avg_speed_kmph"
        ]
        .mean()
        .sort_index()
    )

    st.line_chart(speed_trend)

    # =====================================
    # TRAFFIC RECORDS
    # =====================================

    st.subheader("Traffic Prediction Records")

    st.dataframe(
        filtered_df,
        width="stretch"
    )

    # =====================================
    # DOWNLOAD REPORT
    # =====================================

    st.subheader("Download Traffic Report")

    csv_data = filtered_df.to_csv(
        index=False
    ).encode("utf-8")

    st.download_button(
        label="📥 Download Traffic Report",
        data=csv_data,
        file_name="smart_city_traffic_report.csv",
        mime="text/csv",
        width="stretch"
    )


except Exception as error:

    st.error(
        f"Unable to load BigQuery data: {error}"
    )


# =====================================
# DASHBOARD INFORMATION
# =====================================

st.divider()

st.caption(
    "Smart City Analytics | Cloud + Machine Learning"
)

st.caption(
    "Prototype uses illustrative sample data and "
    "simulated streaming, not live traffic sensors."
)


# =====================================
# AUTOMATIC DASHBOARD REFRESH
# =====================================

st_autorefresh(
    interval=30 * 1000,
    key="traffic_refresh"
)


# =====================================
# LOAD MACHINE LEARNING MODEL
# =====================================

model = joblib.load(
    BASE_DIR / "models" / "traffic_model.pkl"
)

encoder = joblib.load(
    BASE_DIR / "models" / "weather_encoder.pkl"
)


# =====================================
# INTERACTIVE AI TRAFFIC PREDICTION
# =====================================

st.divider()

st.header("🤖 AI Traffic Congestion Prediction")

st.write(
    "Enter traffic details to predict the congestion level."
)

vehicle_count = st.number_input(
    "Number of Vehicles",
    min_value=0,
    max_value=5000,
    value=850
)

avg_speed = st.number_input(
    "Average Speed (km/h)",
    min_value=0,
    max_value=150,
    value=18
)

weather = st.selectbox(
    "Weather Condition",
    ["Clear", "Cloudy", "Rainy"]
)

if st.button("Predict Congestion"):

    weather_encoded = encoder.transform(
        [weather]
    )[0]

    input_data = pd.DataFrame([{
        "vehicle_count": vehicle_count,
        "avg_speed_kmph": avg_speed,
        "weather": weather_encoded
    }])

    prediction = model.predict(input_data)[0]

    st.subheader("Prediction Result")

    if prediction == "High":

        st.error("🔴 High Congestion")

    elif prediction == "Medium":

        st.warning("🟡 Medium Congestion")

    else:

        st.success("🟢 Low Congestion")

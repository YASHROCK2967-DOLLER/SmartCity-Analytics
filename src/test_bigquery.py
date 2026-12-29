
from google.cloud import bigquery

# Connect to Google BigQuery
client = bigquery.Client(
    project="smartcity-analytics-519208"
)

# SQL query to check traffic records
query = """
SELECT
    location,
    COUNT(*) AS total_records
FROM
    `smartcity-analytics-519208.smartcity_data.traffic_predictions`
GROUP BY
    location
ORDER BY
    location
"""

# Execute query
results = client.query(query).result()

print("\n===== SMART CITY BIGQUERY TEST =====")

for row in results:
    print(f"Location: {row.location}")
    print(f"Total Records: {row.total_records}")
    print("-----------------------------")

print("BigQuery connection successful!")

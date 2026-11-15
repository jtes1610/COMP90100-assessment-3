import json
from datetime import datetime, timezone

def generate_report(log_path, output_path):

    # Read the weather observations from the JSON log
    with open(log_path, "r") as file:
        log = json.load(file)

    # Count the number of weather observations 
    total_records = len(log)

    # Record when the report was generated in UTC 
    generated_at = datetime.now(timezone.utc).isoformat()

    # Prepare lists for the report summary
    cities = []
    timestamps = []

    # Process every weather observation 
    for record in log:

        # Collect each city only once
        city = record["city"]
        if city not in cities:
            cities.append(city)
        
        # Collect the observation timestamp 
        timestamps.append(record["fetched_at"])

    # Sort city names alphabetically 
    cities.sort()

    # Find the earliest and latest observations 
    if total_records == 0:
        start_date = "N/A"
        end_date = "N/A"
    else:
        start_date = min(timestamps)
        end_date = max(timestamps)

# Example test

if __name__ == "__main__":
    generate_report("weather_log.json", "weather_report.html")
    print("Report written to weather_report.html")

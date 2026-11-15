# Note: weather.py contains the original (buggy) code
# Replace the contents of weather.py with your debugged code
# before attempting this task

import json
from datetime import datetime, timezone

from weather import get_weather

def fetch_all_cities(cities):
    results = []

    # Process each city in the list
    for city in cities:
        name = city["name"]
        latitude = city["lat"]
        longitude = city["lon"]

        # Fetch weather using the corrected Task 1 function
        weather = get_weather(latitude, longitude)

        # Record when the weather was fetched in UTC 
        fetched_at = datetime.now(timezone.utc).isoformat()

        # Create a weather record for the city
        record = {
            "city": name, 
            "fetched_at": fetched_at,
            "weather": weather
        }

        # Add the record to the results list 
        results.append(record)

    return results

# Example test

if __name__ == "__main__":
    cities = [
        {"name": "Sydney",    "lat": -33.87, "lon": 151.21},
        {"name": "Melbourne", "lat": -37.81, "lon": 144.96},
    ]
 
    results = fetch_all_cities(cities)
    print(f"Fetched {len(results)} of {len(cities)} cities.")
 
    update_log("weather_log.json", results)
    print("Log updated: weather_log.json")
 
    print(json.dumps(summarise_log("weather_log.json"), indent=2))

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

def update_log(log_path, new_results):

    # Start with an empty list 
    log = []

    # Try to read the existing log file 
    try:
        with open(log_path, "r") as file:
            log = json.load(file)

    # If the file does not exist, keep the empty list 
    except FileNotFoundError:
        pass

    # Add the new weather records
    log.extend(new_results)

    # Save the updated log to the file 
    with open(log_path, "w") as file:
        json.dump(log, file, indent=2)

def summarise_log(log_path):

    # Read the existing weather log 
    with open(log_path, "r") as file:
        log = json.load(file)

    # Count the total number of records 
    total_records = len(log)

    # Handle an empty log 
    if total_records == 0:
        return {
            "total_records": 0,
            "cities_tracked": [],
            "latest_fetch": None, 
            "avg_temperature": None
        }
    
    # Prepare variables for the calculations
    cities = []
    latest_fetch = None
    total_temperature = 0

    # Process every record in the log 
    for record in log:

        # Collect unique city names
        city = record["city"]
        if city not in cities:
            cities.append(city)

        # Find the most recent fetch timestamp
        fetched_at = record["fetched_at"]
        if latest_fetch is None or fetched_at > latest_fetch:
            latest_fetch = fetched_at

        # Add the temperature to the running total 
        total_temperature += record["weather"]["temperature"]

    # Sort city names alphabetically
    cities.sort()

    # Calculate the average temperature
    avg_temperature  = round(total_temperature / total_records, 2)

    # Return the required summary dictionary
    return {
        "total_records": total_records,
        "cities_tracked": cities,
        "latest_fetch": latest_fetch,
        "avg_temperature": avg_temperature
    }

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

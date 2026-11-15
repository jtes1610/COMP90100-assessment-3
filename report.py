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

    # Convert weather codes into easy to read descriptions
    
    weather_descriptions = {
        0: "Clear sky",
        1: "Mainly clear",
        2: "Partly cloudy",
        3: "Overcast",
        45: "Fog",
        48: "Depositing rime fog",
        51: "Light drizzle",
        53: "Moderate drizzle",
        55: "Dense drizzle",
        56: "Light freezing drizzle",
        57: "Dense freezing drizzle",
        61: "Slight rain",
        63: "Moderate rain",
        65: "Heavy rain",
        66: "Light freezing rain",
        67: "Heavy freezing rain",
        71: "Slight snow",
        73: "Moderate snow",
        75: "Heavy snow",
        77: "Snow grains",
        80: "Slight rain showers",
        81: "Moderate rain showers",
        82: "Violent rain showers",
        85: "Slight snow showers",
        86: "Heavy snow showers",
        95: "Thunderstorm",
        96: "Thunderstorm with slight hail",
        99: "Thunderstorm with heavy hail"
    }

    # Start building the HTML page
    # Use an f-string to insert the report information into HTML
    html = f"""
    <!DOCTYPE html>
    <html>
    <head>
        <meta charset="UTF-8">
        <title>Weather Report</title>
    </head>
    <body>
        <h1>Weather Report</h1>
        <p>Generated at: {generated_at}</p>

        <h2>Summary</h2>
        <p>Total records: {total_records}</p>
        <p>Cities tracked: {", ".join(cities)}</p>
        <p>Date range: {start_date} to {end_date}</p>

        <h2>Weather Observations</h2>
    """

    # Add the weather table headings
    # Each <th> creates a column in the table

    html += """
        <table border="1">
            <tr>
                <th>City</th>
                <th>Timestamp</th>
                <th>Temperature (°C)</th>
                <th>Windspeed (km/h)</th>
                <th>Weather Description</th>
            </tr>
    """

    # Process each weather observation in the JSON log 
    for record in log:

        # Get the city name and fetch the timestamp 
        city = record["city"]
        timestamp = record["fetched_at"]

        # Get the weather dictionary for this observation 
        weather = record["weather"]

        # Extract the required weather information 
        temperature = weather["temperature"]
        windspeed = weather["windspeed"]
        weathercode = weather["weathercode"]

        # Convert the numeric weather code to a description 
        # Return "Unknown" if the code is not in the dictionary 
        description = weather_descriptions.get(weathercode, "Unknown")

        # Add a new table row for this weather observation 
        # Each <td> creates a cell containing weather data 
        html += f"""
            <tr>
                <td>{city}</td>
                <td>{timestamp}</td>
                <td>{temperature}</td>
                <td>{windspeed}</td>
                <td>{description}</td>
            </tr>
        """
        
    # Close the HTML table and page
    html += """
        </table>
    </body>
    </html>
    """

    # Write the completed HTML report to a file
    with open(output_path, "w", encoding="utf-8") as file:
        file.write(html)
    







# Example test

if __name__ == "__main__":
    generate_report("weather_log.json", "weather_report.html")
    print("Report written to weather_report.html")

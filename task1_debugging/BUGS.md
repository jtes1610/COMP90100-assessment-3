Assessment 3 - Task 1: Weather Fetcher Bug Report

GitHub Repository
https://github.com/jtes1610/COMP90100-assessment-3

Overview

The original weather.py program was designed to retrieve current weather informatin from the Open-Meteo API and save results in a JSON file. 

During debugging, I identified and correct five bugs. These included syntax error, incorrect API parameters, an incorrect return value and an incorrect JSON structure. 

Each bug was correct and committed separately to my Github repository. 

Bug 1 - Incorrect comparison operator

File: weather.py
Original line: 30
Commit: 4ffeee2

How I identified it:
When I ran the weather.py a SyntaxError was disaplayed which indicated that an assignment was being attempted inside an if condition. 

Original code:

if response.status_code = 200:

Corrected code:

if response.status_code == 200:

Explanation and fix:

The original code used the assignment operator (=) instead of the equality comparison operator (==). I replaced it with == so Python could correctly check whether the API returned HTTP status code 200.

Bug 2 - Latitude and longitude swapped

File: weather.py
Original lines: 23-24
Commit: 50d225e

How I identified it:

After correcting the syntax error, the program returned API error: 400. I tested the API request separately and received a successful response with status code 200.

Comparing the working request with the original code showed that latitude and longitude had been reversed. 

Original code:

"latitude": longitude,
"longitude": latitude,

Corrected code:

"latitude": latitude,
"longitude": longitude,

Explanation and fix:

The program was passing Sydney's longitude (151.21) as its latitude. This is outside the valid latitude range of -90 to 90 degrees. 

I corrected the dictionary so each coordinate was assigned to the approproate API parameter. 

After this correction, the API request was successful. 

Bug 3 - Incorrect temperature unit

File: weather.py
Original line: 26
Commit: ae4d805

How I identified it:

The program successfully retrieved weather data but returned temperature of approximately 70.0, which would be too hot if it was in Celsius as required by the function documentation.

Orignal code:

"temperature_unit": "fahrenheit",

Corrected code:

"temperature_unit": "celsius",

Explanation and fix:

The original API request explicity requested Fahrenheit temperatures. 

I changed the parameter to "celsius" and reran the program. The output then showed 21.1, consistent with the temperature retured by the working Celsius API request. 

Bug 4 - Returning only the temperature

File: weather.py
Original line: 32
Commit: bbd8174

How I identified it:

The function documentation specified that get_weather() should return the complete current weather dictionary. 

However, the program returned only the temperature, meaning other information such as wind speed, wind direction and observation time was missing. 

Original code:

return data["current_weather"]["temperature"]

Corrected code:

return data["current_weather"]

Explanation and fix:

The additional ["temperature"] selected a single value from the weather dictionary. 

I removed this lookup so the function returned the complete dictionary supplied by the API. 

After testing, the JSON output contained the full weather information. 

Bug 5 - Incorrect JSON data stucture 

File: weather.py
Original line: 50
Commit: 2785ff0

How I identified it:

When I inspected weather_output.json, the "data" field contained square brackets, indicating that the weather information has been placed inside a list. 

The function documenation required the weather dictionary to be stored directly under the "data" key. 

Original code:

record = {
    "city": city,
    "data": [data]
}

Corrected code:

record = {
    "city": city,
    "data": data
}

Explanation and fix:

The square brackets around data created a list containing the weather dictionary.

I removed the square brackets so the dictionary was stored directly.

The resulting JSOn contained a "city" string and a "data" dictionary, matching the required structure. 

Testing and verification

I tested the program in the terminal using:

python3 weather.py
cat weather_output.json

The corrected JSON output contained the Sydney city label and a complete weather dictionary, including the observation time, temperature, wind speed, wind direction and weather code. 

I also verified the Git commit history using:

git log --oneline

The repository contains an initial commit and five separate bug-fix commits. 

Conclusion

All five identified bugs were corrected. The program now successfully retrieves Sydney weather information from Open-Mateo in Celsius and saves the complete weather dictionary in the required JSON structure. 

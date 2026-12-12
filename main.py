import requests
import time
from database import create_table, insert_weather

# Open-Meteo API URLs
GEOCODING_URL = "https://geocoding-api.open-meteo.com/v1/search"
WEATHER_URL = "https://api.open-meteo.com/v1/forecast"


def get_city_coordinates(city):

    params = {
        "name": city,
        "count": 1,
        "language": "en",
        "format": "json"
    }

    response = requests.get(GEOCODING_URL, params=params, timeout=15)
    response.raise_for_status()

    data = response.json()

    if not data.get("results"):
        print(f"City not found: {city}")
        return None

    location = data["results"][0]

    return {
        "name": location["name"],
        "country": location.get("country", "Unknown"),
        "latitude": location["latitude"],
        "longitude": location["longitude"]
    }


def get_weather(city):

    location = get_city_coordinates(city)

    if location is None:
        return

    params = {
        "latitude": location["latitude"],
        "longitude": location["longitude"],
        "current": (
            "temperature_2m,"
            "relative_humidity_2m,"
            "apparent_temperature,"
            "weather_code,"
            "wind_speed_10m"
        ),
        "timezone": "auto"
    }

    response = requests.get(WEATHER_URL, params=params, timeout=15)
    response.raise_for_status()

    weather = response.json()["current"]
    insert_weather(location, weather)
    print("\n------------------------------")
    print("WEATHER INFORMATION")
    print("------------------------------")

    print("City:", location["name"])
    print("Country:", location["country"])
    print("Temperature:", weather["temperature_2m"], "°C")
    print("Humidity:", weather["relative_humidity_2m"], "%")
    print("Feels Like:", weather["apparent_temperature"], "°C")
    print("Wind Speed:", weather["wind_speed_10m"], "km/h")
    print("Weather Code:", weather["weather_code"])
    print("Recorded At:", weather["time"])




# Initialize database
create_table()

# Get cities from user
city_input = input(
    "\nEnter city names separated by commas: "
)

cities = [
    city.strip()
    for city in city_input.split(",")
    if city.strip()
]

if not cities:
    print("Please enter at least one city.")

else:
    try:
        interval = int(input(
            "Enter collection interval in minutes: "
        ))

        if interval <= 0:
            raise ValueError("Interval must be positive.")

        print("\nAutomatic weather collection started!")
        print("Press CTRL + C to stop.\n")

        while True:

            print("\n========== NEW COLLECTION ==========")

            for city in cities:
                try:
                    get_weather(city)

                except requests.RequestException as error:
                    print(f"API error for {city}: {error}")

            print(
                f"\nNext collection in {interval} minute(s)."
            )

            time.sleep(interval * 60)

    except ValueError as error:
        print("Invalid interval:", error)

    except KeyboardInterrupt:
        print("\nWeather collection stopped.")

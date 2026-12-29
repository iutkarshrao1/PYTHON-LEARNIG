
import json
from urllib.request import urlopen
from urllib.parse import quote

def get_weather(city):
    try:
        url = (
            "https://geocoding-api.open-meteo.com/v1/search"
            "?name=" + quote(city) + "&count=1"
        )

        with urlopen(url) as response:
            location = json.loads(response.read())

        if not location.get("results"):
            print("City not found!")
            return

        place = location["results"][0]
        latitude = place["latitude"]
        longitude = place["longitude"]

        weather_url = (
            "https://api.open-meteo.com/v1/forecast"
            f"?latitude={latitude}&longitude={longitude}"
            "&current=temperature_2m,relative_humidity_2m,wind_speed_10m"
        )

        with urlopen(weather_url) as response:
            data = json.loads(response.read())

        current = data["current"]

        print("\n===== WEATHER REPORT =====")
        print("City:", place["name"])
        print("Country:", place.get("country", ""))
        print("Temperature:", current["temperature_2m"], "°C")
        print("Humidity:", current["relative_humidity_2m"], "%")
        print("Wind Speed:", current["wind_speed_10m"], "km/h")
        print("Updated At:", current["time"])

    except Exception as error:
        print("Unable to fetch weather information.")
        print("Check your internet connection.")

city = input("Enter City Name: ")
get_weather(city)

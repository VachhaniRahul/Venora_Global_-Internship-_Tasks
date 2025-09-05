import requests
import json
import os
import time


class WeatherClient:
    """Simple Weather App using OpenWeatherMap API"""

    def __init__(self, api_key, units="metric"):
        self.api_key = api_key
        self.units = units
        self.cache = {}

    def get_weather(self, city):
      
        if not city:
            print("City name is required.")
            return None

        # check cache (valid for 10 mins)
        if city in self.cache:
            last_time, data = self.cache[city]
            if time.time() - last_time < 600:
                return data

        url = "https://api.openweathermap.org/data/2.5/weather"
        params = {"q": city, "appid": self.api_key, "units": self.units}

        try:
            response = requests.get(url, params=params, timeout=5)
            response.raise_for_status()
        except requests.exceptions.RequestException as e:
            print("Error fetching weather:", e)
            return None

        data = response.json()

       
        if data.get("cod") != 200:
            print("Error:", data.get("message", "Unknown error"))
            return None

      
        result = {
            "city": data["name"] + ", " + data["sys"]["country"],
            "temp": data["main"]["temp"],
            "feels_like": data["main"]["feels_like"],
            "humidity": data["main"]["humidity"],
            "pressure": data["main"]["pressure"],
            "weather": data["weather"][0]["description"],
        }

       
        self.cache[city] = (time.time(), result)
        return result


def pretty_print(weather):
   
    print("=" * 40)
    print("Weather for:", weather["city"])
    print("Condition  :", weather["weather"])
    print("Temperature:", weather["temp"], "°C")
    print("Feels like :", weather["feels_like"], "°C")
    print("Humidity   :", weather["humidity"], "%")
    print("Pressure   :", weather["pressure"], "hPa")
    print("=" * 40)


def main():
    print("=== Weather App ===")

   
    if not os.path.exists("config.json"):
        with open("config.json", "w") as f:
            json.dump({"api_key": ""}, f, indent=2)
        print("Please add your API key to config.json and restart the app.")
        return

    with open("config.json", "r") as f:
        config = json.load(f)
        api_key = config.get("api_key")

    if not api_key:
        print("API key missing in config.json")
        return

    client = WeatherClient(api_key)

    while True:
        city = input("Enter city name (or 'exit'): ").strip()
        if city.lower() == "exit":
            break

        weather = client.get_weather(city)
        if weather:
            pretty_print(weather)


if __name__ == "__main__":
    main()

"""
Travel Weather Tool
-------------------
Shows weather and country information for a city and saves the weather response.

Usage:
    python day3_travel_info.py

Requirements:
    Python 3.8+
    pip install requests python-dotenv
    OPENWEATHER_API_KEY and RESTCOUNTRIES_API_KEY in a .env file
"""

import json
import requests
import os
from dotenv import load_dotenv
from urllib.parse import quote

load_dotenv()

api_key = os.getenv("OPENWEATHER_API_KEY")
restcountries_api_key = os.getenv("RESTCOUNTRIES_API_KEY")
RESTCOUNTRIES_API_URL = "https://api.restcountries.com/countries/v5/codes.alpha_2"


def save_to_file(data, filename):
    with open(filename, "w") as f:
        json.dump(data, f, indent=2)
    print(f"Data saved to {filename}")


def load_from_file(filename):
    with open(filename, "r") as f:
        return json.load(f)


def get_weather(city):
    url = f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={api_key}&units=metric"
    response = requests.get(url)
    if response.status_code == 200:
        return response.json()
    return None


def get_country_info(country_code):
    if not restcountries_api_key:
        print("Missing RESTCOUNTRIES_API_KEY.")
        return None

    url = f"{RESTCOUNTRIES_API_URL}/{quote(country_code, safe='')}"
    response = requests.get(
        url,
        headers={"Authorization": f"Bearer {restcountries_api_key}"},
        timeout=10,
    )
    if response.status_code == 200:
        payload = response.json()
        if isinstance(payload, dict):
            data = payload.get("data")
            if isinstance(data, dict):
                countries = data.get("objects")
                if isinstance(countries, list) and countries:
                    return countries[0]
    return None


def run_tool():
    print("Travel Weather Tool")
    print("-------------------")
    city = input("Enter a city name: ").strip()

    if not city:
        print("No city entered. Exiting.")
        return

    print(f"\nFetching data for {city}...")

    weather_data = get_weather(city)

    if weather_data:
        save_to_file(weather_data, f"{city.lower()}_weather.json")
    else:
        print(f"Could not find weather data for '{city}'. Check the city name and try again.")
        return

    country_code = weather_data["sys"]["country"]
    country_data = get_country_info(country_code)

    print(f"\n=== {city.title()}, {country_code} ===")
    print(f"Temperature : {weather_data['main']['temp']}C")
    print(f"Condition   : {weather_data['weather'][0]['description'].title()}")
    print(f"Humidity    : {weather_data['main']['humidity']}%")
    print(f"Wind        : {weather_data['wind']['speed']} m/s")

    if country_data:
        population = country_data.get("population", 0)
        region = country_data.get("region", "Unknown")
        currency_data = country_data.get("currencies")
        if isinstance(currency_data, dict):
            currencies = ", ".join(currency_data.keys())
        elif isinstance(currency_data, list):
            currencies = ", ".join(
                currency.get("code", "")
                for currency in currency_data
                if isinstance(currency, dict) and currency.get("code")
            )
        else:
            currencies = ""
        print(f"\n=== Country Info ===")
        print(f"Region      : {region}")
        print(f"Population  : {population:,}")
        print(f"Currency    : {currencies}")


if __name__ == "__main__":
    run_tool()
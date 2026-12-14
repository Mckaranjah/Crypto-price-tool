import os
from pathlib import Path
from urllib.parse import quote

import requests
from dotenv import load_dotenv


API_URL = "https://api.restcountries.com/countries/v5/names.common"
load_dotenv(Path(__file__).with_name(".env"))


def get_country_data(country_name):
    api_key = os.getenv("RESTCOUNTRIES_API_KEY")
    if not api_key:
        print(
            "Missing API key. Copy .env.example to .env and add your "
            "RESTCOUNTRIES_API_KEY."
        )
        return None

    url = f"{API_URL}/{quote(country_name, safe='')}"

    try:
        response = requests.get(
            url,
            headers={"Authorization": f"Bearer {api_key}"},
            timeout=10,
        )
        response.raise_for_status()
        payload = response.json()
    except requests.HTTPError as exc:
        status_code = exc.response.status_code if exc.response is not None else None
        if status_code in (401, 403):
            print("The API rejected the key. Check that it is valid and active.")
        elif status_code == 429:
            print("The API request limit was reached. Try again later.")
        else:
            print(f"API request failed with HTTP status {status_code}.")
        return None
    except requests.RequestException as exc:
        print(f"Request failed: {exc}")
        return None
    except ValueError:
        print("Request failed: the API returned invalid JSON.")
        return None

    if not isinstance(payload, dict):
        print("Unexpected response from the API.")
        return None

    errors = payload.get("errors")
    if errors:
        message = errors[0].get("message", "Unknown API error")
        print(f"API request failed: {message}")
        return None

    data = payload.get("data")
    if not isinstance(data, dict):
        print("Unexpected response from the API.")
        return None

    if data.get("_demo"):
        print(
            "The API returned demo data, not the requested country. "
            "Use a real API key in RESTCOUNTRIES_API_KEY."
        )
        return None

    countries = data.get("objects")
    country = countries[0] if isinstance(countries, list) and countries else None
    if not isinstance(country, dict):
        print(f"No data found for {country_name}.")
        return None

    names = country.get("names")
    name = names.get("common", country_name) if isinstance(names, dict) else country_name

    capitals = country.get("capitals")
    capital = "Not available"
    if isinstance(capitals, list) and capitals:
        first_capital = capitals[0]
        if isinstance(first_capital, dict):
            capital = first_capital.get("name", capital)
        elif isinstance(first_capital, str):
            capital = first_capital

    population = country.get("population")
    population_text = f"{population:,}" if isinstance(population, int) else "Not available"

    currencies = country.get("currencies")
    currency = "Not available"
    if isinstance(currencies, list) and currencies and isinstance(currencies[0], dict):
        currency = currencies[0].get("code", currency)
    elif isinstance(currencies, dict):
        currency = currencies.get("code") or next(iter(currencies), currency)

    print(f"Country: {name}")
    print(f"Capital: {capital}")
    print(f"Population: {population_text}")
    print(f"Currency: {currency}")
    return country


if __name__ == "__main__":
    get_country_data("Kenya")

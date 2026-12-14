# Travel Weather Tool

Enter a city to view its current weather and country details. The tool also saves
the raw weather response as `<city>_weather.json` in the current folder.

## Requirements

- Python 3.8+
- Install dependencies: `pip install requests python-dotenv`
- Add both API keys to `.env`:
  - `OPENWEATHER_API_KEY`
  - `RESTCOUNTRIES_API_KEY`

## Stack

- Python
- Requests
- python-dotenv
- OpenWeather API
- REST Countries API

## Run

```powershell
python day3_travel_info.py
```

Enter a city when prompted.

To load a saved response from another Python file:

```python
from day3_travel_info import load_from_file

data = load_from_file("nairobi_weather.json")
print(data["main"]["temp"])
```

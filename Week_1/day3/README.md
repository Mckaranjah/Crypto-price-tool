# Travel Weather Tool

Shows current weather and country information for any city using OpenWeather and REST Countries. The tool also saves the raw weather response as `<city>_weather.json`.

## Setup

1. Clone the repository and open the `Week_1/day3` folder.
2. Install the dependencies:

   ```powershell
   python -m pip install requests python-dotenv
   ```

3. Create a `.env` file in this folder:

   ```env
   OPENWEATHER_API_KEY=your_key_here
   RESTCOUNTRIES_API_KEY=optional_key_here
   ```

4. Get a free OpenWeather key at [openweathermap.org](https://openweathermap.org/). `RESTCOUNTRIES_API_KEY` is optional; when omitted, the public REST Countries API is used.

## Usage

```powershell
python day3_travel_info.py
```

Enter a city when prompted.

## Example Output

```text
Enter a city name: Nairobi

=== Nairobi, KE ===
Temperature : 22C
Condition   : Partly Cloudy
Humidity    : 65%
Wind        : 3.6 m/s

=== Country Info ===
Region      : Africa
Population  : 55,100,000
Currency    : KES
```

The weather response is saved in `nairobi_weather.json`.

To load a saved response from another Python file:

```python
from day3_travel_info import load_from_file

data = load_from_file("nairobi_weather.json")
print(data["main"]["temp"])
```

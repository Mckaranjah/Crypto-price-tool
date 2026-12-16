# Cryptocurrency Price Tool

Shows the latest Bitcoin, Ethereum, and Solana prices in USD using the CoinGecko API.

The project also includes `day1_countries.py`, which displays basic country information from the REST Countries API.

## Setup

1. Clone the repository and open the `Week_1/day1` folder.
2. Install the dependencies:

   ```powershell
   python -m pip install -r requirements.txt
   ```

## Usage

Run the cryptocurrency tool:

```powershell
python day1_crypto.py
```

Run the country information tool:

```powershell
python day1_countries.py
```

No API key is required for the country tool, although `RESTCOUNTRIES_API_KEY` can optionally be set in a `.env` file for commercial API access.

## Example Output

```text
Cryptocurrency Prices
Source: CoinGecko | Currency: USD
----------------------------------------------
Bitcoin      $95,000.00  |  24-hour change: +2.15%
Ethereum     $3,200.00   |  24-hour change: -0.40%
Solana       $180.00     |  24-hour change: +1.25%
```

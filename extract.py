import requests
import pandas as pd
from datetime import datetime, timezone

def extract_market_data(top_n=250, vs_currency="usd"):
    """
    Pull live market data for the top N cryptocurrencies from CoinGecko.
    Returns a pandas DataFrame.
    """
    url = "https://api.coingecko.com/api/v3/coins/markets"
    params = {
        "vs_currency": vs_currency,
        "order": "market_cap_desc",
        "per_page": top_n,
        "page": 1,
        "sparkline": False,
        "price_change_percentage": "24h"
    }

    response = requests.get(url, params=params, timeout=10)
    response.raise_for_status()  # stops here with a clear error if the API call failed

    data = response.json()
    df = pd.DataFrame(data)

    # Tag every row with the exact moment we pulled it - this is what lets us
    # build a real time series once the cron job runs this multiple times
    df["snapshot_time"] = datetime.now(timezone.utc)

    return df


if __name__ == "__main__":
    df = extract_market_data(top_n=250)
    print(f"Pulled {len(df)} coins at {df['snapshot_time'].iloc[0]}")
    print(df[["id", "symbol", "current_price", "market_cap", "total_volume"]].head(10))

import pandas as pd

def clean_market_data(df):
    """
    Clean and transform raw CoinGecko market data.
    Returns a cleaned pandas DataFrame ready for loading into Postgres.
    """
    columns_to_keep = [
        "id", "symbol", "name", "current_price", "market_cap",
        "market_cap_rank", "total_volume", "high_24h", "low_24h",
        "price_change_percentage_24h", "circulating_supply",
        "total_supply", "max_supply", "ath", "atl", "snapshot_time"
    ]
    df = df[columns_to_keep].copy()

    df = df.dropna(subset=["current_price", "market_cap"])

    numeric_cols = [
        "current_price", "market_cap", "market_cap_rank", "total_volume",
        "high_24h", "low_24h", "price_change_percentage_24h",
        "circulating_supply", "total_supply", "max_supply", "ath", "atl"
    ]
    for col in numeric_cols:
        df[col] = pd.to_numeric(df[col], errors="coerce")

    df["movement"] = df["price_change_percentage_24h"].apply(
        lambda x: "Gainer" if x > 0 else ("Loser" if x < 0 else "Flat")
    )

    return df


if __name__ == "__main__":
    from extract import extract_market_data
    raw_df = extract_market_data(top_n=50)
    clean_df = clean_market_data(raw_df)
    print(f"Cleaned data: {len(clean_df)} rows, {clean_df.isna().sum().sum()} missing values remaining")
    print(clean_df[["id", "current_price", "market_cap", "movement"]].head(10))

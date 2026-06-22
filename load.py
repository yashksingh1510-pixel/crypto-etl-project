import os
import pandas as pd
import psycopg2
from psycopg2.extras import execute_values
from dotenv import load_dotenv

load_dotenv()

def get_connection():
    return psycopg2.connect(
        host=os.getenv("DB_HOST"),
        port=os.getenv("DB_PORT"),
        dbname=os.getenv("DB_NAME"),
        user=os.getenv("DB_USER"),
        password=os.getenv("DB_PASSWORD")
    )

CREATE_TABLE_SQL = """
CREATE TABLE IF NOT EXISTS crypto_snapshots (
    id SERIAL PRIMARY KEY,
    coin_id TEXT,
    symbol TEXT,
    name TEXT,
    current_price NUMERIC,
    market_cap NUMERIC,
    market_cap_rank INTEGER,
    total_volume NUMERIC,
    high_24h NUMERIC,
    low_24h NUMERIC,
    price_change_percentage_24h NUMERIC,
    circulating_supply NUMERIC,
    total_supply NUMERIC,
    max_supply NUMERIC,
    ath NUMERIC,
    atl NUMERIC,
    movement TEXT,
    snapshot_time TIMESTAMPTZ
);
"""

def load_to_postgres(df):
    conn = get_connection()
    cur = conn.cursor()
    cur.execute(CREATE_TABLE_SQL)
    conn.commit()

    df = df.rename(columns={"id": "coin_id"})
    columns = [
        "coin_id", "symbol", "name", "current_price", "market_cap",
        "market_cap_rank", "total_volume", "high_24h", "low_24h",
        "price_change_percentage_24h", "circulating_supply",
        "total_supply", "max_supply", "ath", "atl", "movement", "snapshot_time"
    ]

    # Swap pandas' NaN for real SQL NULLs - psycopg2 needs Python None, not NaN
    clean = df[columns].astype(object).where(pd.notnull(df[columns]), None)
    values = [tuple(row) for row in clean.to_numpy()]

    insert_sql = f"INSERT INTO crypto_snapshots ({', '.join(columns)}) VALUES %s"
    execute_values(cur, insert_sql, values)
    conn.commit()

    cur.close()
    conn.close()
    print(f"Loaded {len(df)} rows into crypto_snapshots")


if __name__ == "__main__":
    from extract import extract_market_data
    from transform import clean_market_data

    raw_df = extract_market_data(top_n=250)
    clean_df = clean_market_data(raw_df)
    load_to_postgres(clean_df)

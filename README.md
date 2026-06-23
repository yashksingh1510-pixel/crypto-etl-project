# Crypto Market Monitoring Dashboard

An end-to-end ETL pipeline that extracts live cryptocurrency market data, cleans it, loads it into a relational database, and visualizes it through both Python and Tableau dashboards - built for the MADSC301 Business Intelligence final assignment.

## Business Case

Investment and market monitoring teams need an up-to-date view of cryptocurrency market trends - which coins dominate by market cap, which are gaining or losing value, and how prices move over time. This pipeline automates the collection of that data on a recurring schedule, so analysts always have fresh, clean data to work from instead of manually checking prices.

## Architecture

CoinGecko API --> Extract (Python) --> Transform/Clean (pandas) --> Load (PostgreSQL)
                                                                          |
                                                                          v
                                          Cron (hourly schedule) automates the above
                                                                          |
                                                                          v
                                     Jupyter (pandas/matplotlib) + Tableau Public Dashboard

## Tech Stack

- Extraction: Python, requests, CoinGecko API (top 250 coins by market cap)
- Transformation: pandas (null handling, type coercion, derived fields)
- Storage: PostgreSQL
- Orchestration: cron (hourly scheduled runs via run_pipeline.sh)
- Analysis and Visualization: Jupyter Notebook (pandas, matplotlib), Tableau Public
- Environment management: Python venv, .env for credentials (excluded from version control)

## Pipeline Stages

1. Extract (extract.py) - Calls the CoinGecko coins/markets endpoint and returns live market data for the top 250 cryptocurrencies as a pandas DataFrame, tagged with a UTC snapshot timestamp.
2. Transform (transform.py) - Drops rows missing critical fields, coerces all numeric columns to proper types, and adds a derived movement column (Gainer/Loser/Flat) based on 24h price change.
3. Load (load.py) - Creates the crypto_snapshots table (if it does not exist) with an explicit schema, and batch-inserts cleaned rows into PostgreSQL.
4. Orchestrate (run_pipeline.sh plus cron) - Runs the full extract, transform, load pipeline automatically every hour, logging output to pipeline.log.
5. Analyze and Visualize (analysis.ipynb plus Tableau) - Reads accumulated snapshots from PostgreSQL and produces:
   - Market cap ranking (bar chart)
   - 24h price movers (bar chart)
   - Gainers vs losers split (pie chart)
   - Price trend over time (line chart, log scale)
   - Total trading volume over time (area chart)

## Dashboard

Live Tableau Dashboard: https://public.tableau.com/app/profile/yashkumar.singh2638/viz/CryptoMarketMonitoringDashboard/CrytoMonitoring

## Setup and Usage

Clone the repo:
git clone https://github.com/yashksingh1510-pixel/crypto-etl-project.git
cd crypto-etl-project

Set up the environment:
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt

Configure your database connection by creating a .env file with:
DB_HOST=localhost
DB_PORT=5431
DB_NAME=crypto_db
DB_USER=your_postgres_user
DB_PASSWORD=

Run the pipeline manually:
python3 load.py

Or schedule it with cron - see run_pipeline.sh for the automated version.

## Challenges and Improvements

- Challenge: Coins at very different price scales (e.g. Bitcoin vs smaller altcoins) made the price trend line chart unreadable on a linear scale - solved by switching to a logarithmic axis.
- Challenge: Ensuring the dataset grows meaningfully over a short window - addressed by combining hourly cron runs with manual pipeline executions and increasing snapshot size from 50 to 250 coins.
- Future improvements: Add a simple ML model (e.g. predicting next-hour price direction), containerize the pipeline with Docker, and add failure-notification alerts.

## Author

Yashkumar Singh - MADSC301 Business Intelligence, EU Business School Munich

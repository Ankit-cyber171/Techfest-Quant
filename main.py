# main.py

import os
from backtesting.backtest_framework import main as run_backtest_main
from utils.data_fetcher import fetch_historical_data, get_nifty500_tickers
import pandas as pd

def fetch_and_prepare_data():
    """Fetches data if it doesn't exist."""
    data_path = 'data/nifty500_historical_data.csv'
    if not os.path.exists(data_path):
        print("Data file not found. Fetching historical data...")
        tickers = get_nifty500_tickers()
        start_date = '2020-01-01'
        end_date = '2025-01-01'
        nifty500_data = fetch_historical_data(tickers, start_date, end_date)
        nifty500_data.to_csv(data_path)
        print(f"Data saved to {data_path}")
    else:
        print("Data file already exists. Skipping data fetch.")

if __name__ == '__main__':
    # 1. Ensure data is available
    fetch_and_prepare_data()
    
    # 2. Run the backtesting framework
    run_backtest_main()
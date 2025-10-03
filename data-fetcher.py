# utils/data_fetcher.py

import pandas as pd
import yfinance as yf
from tqdm import tqdm

def get_nifty500_tickers():
    """
    This function would ideally fetch the list of Nifty 500 tickers.
    For this example, we'll use a small, static list. In a real
    scenario, you would scrape this from a reliable source like NSE India.
    """
    # This is a sample list. Replace with actual Nifty 500 tickers.
    return ['INFY.NS', 'RELIANCE.NS', 'HDFCBANK.NS', 'TCS.NS', 'ICICIBANK.NS']

def fetch_historical_data(tickers, start_date, end_date):
    """
    Fetches historical OHLCV data for a list of tickers.
    """
    data = pd.DataFrame()
    for ticker in tqdm(tickers, desc="Fetching data"):
        try:
            stock_data = yf.download(ticker, start=start_date, end=end_date, progress=False)
            if not stock_data.empty:
                stock_data['Ticker'] = ticker
                data = pd.concat([data, stock_data])
        except Exception as e:
            print(f"Could not fetch data for {ticker}: {e}")
            continue
    
    if data.empty:
        raise ValueError("No data fetched. Check tickers and dates.")
    
    # Store data in a multi-index DataFrame for easier slicing later
    data = data.reset_index().set_index(['Date', 'Ticker']).sort_index()
    return data

if __name__ == '__main__':
    tickers = get_nifty500_tickers()
    start_date = '2020-01-01'
    end_date = '2025-01-01'
    print(f"Fetching data for {len(tickers)} tickers from {start_date} to {end_date}...")
    nifty500_data = fetch_historical_data(tickers, start_date, end_date)
    
    # Save to CSV
    output_path = '../data/nifty500_historical_data.csv'
    nifty500_data.to_csv(output_path)
    print(f"Data saved to {output_path}")
    print(nifty500_data.head())
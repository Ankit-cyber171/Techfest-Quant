# backtesting/backtest_framework.py

import pandas as pd
from backtesting import Backtest
from backtesting.lib import TrailingStopLoss, SignalStrategy
from strategies.simple_moving_average import SMACrossoverStrategy
import warnings

warnings.filterwarnings('ignore') # Suppress a backtesting.py warning

def run_backtest(strategy, data, commission=0.001, cash=1000000, exclusive_orders=False):
    """
    Runs a backtest on the given strategy and data.
    """
    bt = Backtest(
        data,
        strategy,
        cash=cash,
        commission=commission, # Represents transaction costs
        exclusive_orders=exclusive_orders, # Only one order per bar
        # You can add more constraints here, e.g., margin,
        # trade size, etc. for more realistic simulation.
    )
    
    # Run the backtest and get the results
    stats = bt.run()
    
    # Print a summary of the key performance metrics
    print("\n--- Backtest Results Summary ---")
    print(f"Strategy: {strategy.__name__}")
    print(f"Initial Cash: {cash:,.2f}")
    print(f"Final Equity: {stats['Equity Final [$]']:,.2f}")
    print(f"Annualized Return (%): {stats['Return (Ann.) [%]']:.2f}")
    print(f"Maximum Drawdown (%): {stats['Max. Drawdown [%]']:.2f}")
    print(f"Sharpe Ratio: {stats['Sharpe Ratio']:.2f}")
    print(f"Total Trades: {stats['# Trades']}")
    
    return stats, bt

def main():
    """
    Main function to load data, run backtests, and plot results.
    """
    # Load the historical data
    try:
        data_path = '../data/nifty500_historical_data.csv'
        df = pd.read_csv(data_path, parse_dates=['Date'], index_col=['Date', 'Ticker'])
        # For simplicity, we'll backtest on a single stock first
        single_stock_data = df.loc[(slice(None), 'RELIANCE.NS'), :].droplevel('Ticker')
        print(f"Loaded data for RELIANCE.NS from {single_stock_data.index.min().date()} to {single_stock_data.index.max().date()}")
        
    except FileNotFoundError:
        print(f"Data file not found at {data_path}. Please run `utils/data_fetcher.py` first.")
        return

    # Backtest the SMACrossover strategy
    print("\n--- Running SMACrossover Strategy Backtest on RELIANCE.NS ---")
    stats, bt = run_backtest(SMACrossoverStrategy, single_stock_data)

    # To visualize the results (requires matplotlib)
    # bt.plot()
    # Note: If running in a script, you might need to
    # save the plot to a file: bt.plot(filename="backtest_results.html")

    # --- Multi-Asset Backtesting Simulation ---
    # The backtesting.py library currently does not have a native
    # multi-asset backtesting feature. A common approach is to
    # backtest each asset individually and then combine the results
    # or to simulate the portfolio logic within the strategy.
    
    print("\n--- Simulating Multi-Asset Portfolio ---")
    tickers = ['RELIANCE.NS', 'INFY.NS', 'TCS.NS'] # Sample tickers
    portfolio_results = {}
    
    for ticker in tickers:
        try:
            stock_data = df.loc[(slice(None), ticker), :].droplevel('Ticker')
            print(f"\nBacktesting {ticker}...")
            stats, _ = run_backtest(SMACrossoverStrategy, stock_data, cash=300000) # Allocate portion of cash
            portfolio_results[ticker] = stats
        except KeyError:
            print(f"Data for {ticker} not found in the DataFrame.")
            continue

    # You would then analyze these individual results to see which
    # assets or strategies performed best.
    # A more advanced approach would be to write a custom strategy
    # that manages positions across multiple instruments.
    # This involves building a `DataFrame` where each column is an
    # instrument's price series and then iterating through it.

if __name__ == '__main__':
    main()
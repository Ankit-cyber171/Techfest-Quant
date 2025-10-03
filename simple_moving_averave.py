# strategies/simple_moving_average.py

import pandas as pd
import numpy as np
from backtesting import Strategy, Backtest
from backtesting.lib import crossover

class SMACrossoverStrategy(Strategy):
    """
    Simple Moving Average Crossover Strategy.
    Buys when the fast moving average crosses above the slow moving average.
    Sells when the fast moving average crosses below the slow moving average.
    """
    n1 = 50  # Fast moving average period
    n2 = 200 # Slow moving average period

    def init(self):
        """
        Initializes the indicators and necessary data.
        """
        self.sma1 = self.I(pd.Series, self.data.Close.rolling(self.n1).mean)
        self.sma2 = self.I(pd.Series, self.data.Close.rolling(self.n2).mean)

    def next(self):
        """
        Defines the trading rules for each time step.
        """
        # Ensure we have enough data for both SMAs
        if len(self.data) < max(self.n1, self.n2):
            return

        # Buy signal: Fast SMA crosses above Slow SMA
        if crossover(self.sma1, self.sma2):
            self.buy()

        # Sell signal: Fast SMA crosses below Slow SMA
        elif crossover(self.sma2, self.sma1):
            self.sell()
import pandas as pd
import numpy as np
import requests
import scipy
import matplotlib
import os
from dotenv import load_dotenv
import json
import yfinance as yf
from datetime import datetime, timedelta,timezone
import time
from zoneinfo import ZoneInfo
def volatility_calculator_tester(stock_i_ticker): #parameter is a ticker object from yfinance library. This function will calculate the volatility of the stock ticker i over the past 55 days(including non trading days) and return a dataframe with the volatility for each day.
    data = stock_i_ticker.history(period="55d", interval = "5m")
    data.index = data.index.tz_convert("UTC")
    df = pd.DataFrame(data)
    df['returns'] = df['Close']/df['Close'].shift(1) - 1
    df['volatility'] = df['returns'].std()*np.sqrt(252)
    return df
def volatility_calculator(stock_i_ticker, days): #parameter is a ticker object from yfinance library. This function will calculate the volatility of the stock ticker i over the past 55 days(including non trading days) and return a dataframe with the volatility for each day.
    data = stock_i_ticker.history(period=f"{days}d", interval = "5m")
    data.index = data.index.tz_convert("UTC")
    df = pd.DataFrame(data)
    for x in range(days):
        
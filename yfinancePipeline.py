import pandas as pd
import numpy as np
import requests
import scipy
import matplotlib
import os
from dotenv import load_dotenv
import json
import yfinance as yf
from datetime import datetime, timedelta,timezone,date
import time
from math import *
from zoneinfo import ZoneInfo
def volatility_calculator_tester(stock_i_ticker): 
    data = stock_i_ticker.history(period="55d", interval = "5m")
    data.index = data.index.tz_convert("UTC")
    df = pd.DataFrame(data)
    df['returns'] = df['Close']/df['Close'].shift(1) - 1
    df['volatility'] = df['returns'].std()*np.sqrt(252)
    return df
def volatility_calculator(stock_i_ticker, days):
    data = stock_i_ticker.history(period=f"{days}d", interval = "5m")
    data.index = data.index.tz_convert("UTC")
    df = pd.DataFrame(data)

string = "NVDA"
nvda_ticker = yf.Ticker("NVDA")
rows_of_volatility = []
data = nvda_ticker.history(period="55d",interval="5m")
trading_days = set(data.index.date) #every date that has candles, so weekends and holidays are never in here
for i in range(54,-1,-1):
    target_day = date.today()-timedelta(days=i)
    if target_day in trading_days:
        day = data.loc[str(target_day)] #only the 5 minute candles from target_day
        day_returns = day['Close']/day['Close'].shift(1)-1 #returns calculated inside the day so the first row is NaN instead of the overnight gap
        current_volatility = sqrt(78)*sqrt((((day_returns-day_returns.mean())**2).sum()/(len(day_returns)-2)))
        rows_of_volatility.append({'date': target_day, 'volatility': current_volatility})
volatility_df = pd.DataFrame(rows_of_volatility)
print(volatility_df)
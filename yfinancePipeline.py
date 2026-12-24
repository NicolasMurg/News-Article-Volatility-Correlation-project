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
def volatility_calculator(stock):
    string = stock
    stock_ticker = yf.Ticker(stock)
    rows_of_volatility = []
    data = stock_ticker.history(period="55d",interval="5m")
    trading_days = set(data.index.date) #every date that has candles, so weekends and holidays are never in here
    for i in range(54,-1,-1):
        target_day = date.today()-timedelta(days=i)
        if target_day in trading_days:
            day = data.loc[str(target_day)] #only the 5 minute candles from target_day
            day_returns = day['Open']/day['Open'].shift(1)-1 #open-to-open returns, 9:30 open -> 3:55 open. The first row is NaN instead of the overnight gap
            last_5 = day['Close'].iloc[-1]/day['Open'].iloc[-1]-1 #the last 5 minutes, 3:55 open -> 4:00 close
            day_returns = pd.concat([day_returns, pd.Series([last_5])]) #add it to the returns so all 78 five-minute moves are counted
            current_volatility = sqrt(78)*sqrt((((day_returns-day_returns.mean())**2).sum()/(len(day_returns)-2)))
            rows_of_volatility.append({'date': target_day, 'volatility': current_volatility})
    volatility_df = pd.DataFrame(rows_of_volatility)
    return volatility_df
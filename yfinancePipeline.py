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
def volatility_calculator_stock_i(stock_i_ticker): #parameter is a ticker object from yfinance library. This function will calculate the volatility of the stock ticker i over the past 55 days(including non trading days) and return a dataframe with the volatility for each day.
    data = stock_i_ticker.history(period="55d", interval = "5m")
    data.index = data.index.tz_convert("UTC")
    

import pandas as pd
import numpy as np
import requests
import scipy
import matplotlib
import os
from dotenv import load_dotenv
import json
import yfinance as yf
from datetime import datetime, timedelta, time,timezone
from zoneinfo import ZoneInfo

load_dotenv()
API_KEY = os.getenv("ALPHAVANTAGE_API_KEY")
print(API_KEY is None)
local_now = datetime.now().astimezone()
utc_now = local_now.astimezone(timezone.utc)
EASTERN = ZoneInfo("America/New_York")
eastern_now = datetime.now(EASTERN)
utc_now = eastern_now.astimezone(timezone.utc)
print(eastern_now)
print(utc_now)
ALPHAVANTAGE_URL = "https://www.alphavantage.co/query"

def testTechStocks():
    return["NVDA", "AAPL", "MSFT", "AMD", "AVGO"]
def testFinanceStocks():
    return["JPM", "BAC", "GS", "MS", "C"]
def amountOfDaysInMonths():
    return[31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31]
NumOfDaysInMonths = amountOfDaysInMonths()
def NewsArticleCleanerForStockI(stock=""):
    if stock == "":
        return "Please input a valid Stock TICKER"
    for x in range(6):
        
        parameters = {'function': 'NEWS_SENTIMENT'
                    ,'tickers': stock
                    ,'time_from': "20260808T0930"
                    ,'time_to': "20260820T0930"
                    ,'sort': "LATEST"
                    ,'limit' : 1000}
print((str(eastern_now)))
print((str(utc_now)))
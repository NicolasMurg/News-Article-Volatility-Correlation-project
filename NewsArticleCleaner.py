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
def sixty_day_slicer(current_date,count):
    #Will get the current date and slice it according to the count of the loop. Each loop will slice 10 days from the current date.
    #This will also output the datetime object into a string that can be used in the API call to Alpha Vantage.
    f_days_ago = ""
    t_days_ago = ""
    if count == 0:
        f_days_ago = str(current_date - timedelta(days=59))
        t_days_ago = str(current_date - timedelta(days=50))
    else:
        f_days_ago = str(current_date - timedelta(days=60-(count*10)))
        t_days_ago = str(current_date - timedelta(days=50-(count*10)))
    alpha_f_days_ago = f_days_ago[0:10].replace("-","")+"T1330"
    alpha_t_days_ago = t_days_ago[0:10].replace("-","")+"T1330"

def NewsArticleCleanerForStockI(stock=""):
    if stock == "":
        return "Please input a valid Stock TICKER"
    for x in range(6):
        
        parameters = {'function': 'NEWS_SENTIMENT'
                    ,'tickers': stock
                    ,'time_from': "20260701T0930"
                    ,'time_to': "20260801T0930"
                    ,'sort': "LATEST"
                    ,'limit' : 1000}
print((str(eastern_now)))
print((str(utc_now)))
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
def sixty_day_slicer(current_date,count):
    #Will get the current date and slice it according to the count of the loop. Each loop will slice 10 days from the current date.
    #This will also output the datetime object into a string that can be used in the API call to Alpha Vantage.
    f_days_ago = ""
    t_days_ago = ""
    if count == 0:
        f_days_ago = str(current_date - timedelta(days=59))
        t_days_ago = str(current_date - timedelta(days=55))
    else:
        f_days_ago = str(current_date - timedelta(days=60-(count*5)))
        t_days_ago = str(current_date - timedelta(days=55-(count*5)))
    alpha_f_days_ago = f_days_ago[0:10].replace("-","")+"T1330"
    alpha_t_days_ago = t_days_ago[0:10].replace("-","")+"T2130"
    return alpha_f_days_ago,alpha_t_days_ago

def NewsArticleCleanerForStockI(stock_i=""):
    #Uses the slicer annd pieces the data together depending on the amount of slices together. This is because the API only allows for 1000 articles per call and we want to get as many articles as possible.
    #add TEMPORARY num_articles_ob_per_slice to return the number of articles per slice so we can see how many articles we are getting per slice and if we are getting the max amount(1000) of articles per slice.
    news_article_object_slices = []
    num_articles_ob_per_slice = []
    if stock_i == "":
        return "Please input a valid Stock TICKER"
    for x in range(12):
        a_from,a_to = sixty_day_slicer(utc_now,x)
        parameters = {'function': 'NEWS_SENTIMENT'
                    ,'tickers': stock_i
                    ,'time_from': a_from
                    ,'time_to': a_to
                    ,'sort': "EARLIEST"
                    ,'limit' : 1000
                    ,'apikey': API_KEY}
        ALPHAVANTAGE_Response = requests.get(ALPHAVANTAGE_URL,params=parameters)
        ALPHAVANTAGE_Response_str = json.dumps(ALPHAVANTAGE_Response.json())
        ALPHAVANTAGE_Response_dict = json.loads(ALPHAVANTAGE_Response_str)
        Stock_Articles_Current_Slice = ALPHAVANTAGE_Response_dict['feed']
        Num_Stock_Articles_Current_Slice = len(Stock_Articles_Current_Slice)
        num_articles_ob_per_slice.append(Num_Stock_Articles_Current_Slice)
        for x in range(Num_Stock_Articles_Current_Slice):
            news_article_object_slices.append(ALPHAVANTAGE_Response_dict['feed'][x])
        time.sleep(1.1)
    return news_article_object_slices, num_articles_ob_per_slice



        
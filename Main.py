import pandas as pd
import numpy as np
import requests
import scipy
import matplotlib
import os
from dotenv import load_dotenv
import json
import yfinance as yf
from datetime import datetime, timedelta
#Make sure your env file is named ".env"

load_dotenv()
API_KEY = os.getenv("ALPHAVANTAGE_API_KEY")
print(API_KEY is None)
Alpha_URL = "https://www.alphavantage.co/query"
parameters = {'function': 'NEWS_SENTIMENT',
              'tickers': 'AAPL'
              ,'time_from':"20260720T0102"
              ,'time_to':"20260801T0102"
              ,'sort' : 'EARLIEST'
              ,'limit':1000
              ,'apikey': API_KEY}
ALPHAVANTAGE_Response = requests.get(Alpha_URL,params = parameters)
print(ALPHAVANTAGE_Response.json())
ALPHAVANTAGE_Response_str = json.dumps(ALPHAVANTAGE_Response.json())
ALPHAVANTAGE_Response_dict = json.loads(ALPHAVANTAGE_Response_str)
Stock_Articles = ALPHAVANTAGE_Response_dict['feed']
print(len(Stock_Articles))
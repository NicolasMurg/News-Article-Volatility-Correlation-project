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
from NewsArticleCleaner import *
#Make sure your env file is named ".env"


Tech_Stocks = ["NVDA", "AAPL", "MSFT", "AMD", "AVGO"]
Finance_Stocks = ["JPM", "BAC", "GS", "MS", "C"]

entire_stock_i_feed, num_articles_per_slice = NewsArticleCleanerForStockI("NVDA")

for x in range(len(entire_stock_i_feed)):
    print(entire_stock_i_feed[x]['time_published'])
print(len(entire_stock_i_feed))
print(num_articles_per_slice)
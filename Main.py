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
from yfinancePipeline import *
#Make sure your env file is named ".env"


Tech_Stocks = ["NVDA", "AAPL", "MSFT", "AMD", "AVGO"]
Finance_Stocks = ["JPM", "BAC", "GS", "MS", "C"]

entire_stock_i_feed, num_articles_per_slice = NewsArticleCleanerForStockI("NVDA")
news_article_df, news_articles_each_day, num_articles_per_day = News_Article_df_Creator_Stock_i(entire_stock_i_feed,"NVDA")
print(len(entire_stock_i_feed))
print(num_articles_per_slice)
print(num_articles_per_day)
news_article_df['num_articles_perhour'] = news_article_df['num_articles'] / news_article_df['window_hours']
print(news_article_df)
wow = volatility_calculator(yf.ticker("NVDA"), len(news_article_df))
import pandas as pd
import numpy as np
import requests
import scipy
import matplotlib
import os
from dotenv import load_dotenv
import json
import yfinance as yf
from math import *
from datetime import datetime, timedelta
from NewsArticleCleaner import *
from yfinancePipeline import *
from statistical_analysis import *
#Make sure your env file is named ".env"


Tech_Stocks = ["NVDA", "AAPL", "MSFT", "AMD", "AVGO"]
Finance_Stocks = ["JPM", "BAC", "GS", "MS", "C"]
Tech_Stocks_dfs = {}
Finance_Stocks_dfs = {}
for i in range(len(Tech_Stocks)):
    entire_stock_i_feed, num_articles_per_slice = NewsArticleCleanerForStockI(Tech_Stocks[i])
    news_article_df, news_articles_each_day, num_articles_per_day = News_Article_df_Creator_Stock_i(entire_stock_i_feed,Tech_Stocks[i])
    print(len(entire_stock_i_feed))
    print(num_articles_per_slice)
    print(num_articles_per_day)
    news_article_df['num_articles_perhour'] = news_article_df['num_articles'] / news_article_df['window_hours']
    print(news_article_df)
    stock_volatilities = volatility_calculator(Tech_Stocks[i])
    Tech_Stocks_dfs[Tech_Stocks[i]]=pd.concat([news_article_df.iloc[:-1],stock_volatilities],axis=1)
for i in range(len(Finance_Stocks)):
    entire_stock_i_feed, num_articles_per_slice = NewsArticleCleanerForStockI(Finance_Stocks[i])
    news_article_df, news_articles_each_day, num_articles_per_day = News_Article_df_Creator_Stock_i(entire_stock_i_feed,Finance_Stocks[i])
    print(len(entire_stock_i_feed))
    print(num_articles_per_slice)
    print(num_articles_per_day)
    news_article_df['num_articles_perhour'] = news_article_df['num_articles'] / news_article_df['window_hours']
    print(news_article_df)
    stock_volatilities = volatility_calculator(Finance_Stocks[i])
    Finance_Stocks_dfs[Finance_Stocks[i]]=pd.concat([news_article_df.iloc[:-1],stock_volatilities],axis=1)
displayPlotInfo(len(Tech_Stocks_dfs),'num_articles_perhour','volatility',Tech_Stocks_dfs)
displayPlotInfo(len(Finance_Stocks_dfs),'num_articles_perhour','volatility',Finance_Stocks_dfs)
for i in range(5):
    R2_f = Finance_Stocks_dfs[Finance_Stocks[i]]['num_articles_perhour'].corr(Finance_Stocks_dfs[Finance_Stocks[i]]['volatility'])**2
    R2_t = Tech_Stocks_dfs[Tech_Stocks[i]]['num_articles_perhour'].corr(Tech_Stocks_dfs[Tech_Stocks[i]]['volatility'])**2
    print(R2_t,R2_f)
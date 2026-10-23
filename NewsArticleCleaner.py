import pandas as pd
import numpy as np
import requests
import scipy
import matplotlib
import os
from dotenv import load_dotenv
import json
import yfinance as yf
from datetime import datetime, timedelta,timezone,time as datetime_time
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
WHITELIST = {"Yahoo Finance", "Investing.com", "Kalkine Media", "24/7 Wall St.", "Yahoo Finance Singapore","TipRanks", "MarketWatch", "SiliconANGLE", "Inc.com", "The Business Journals"}
def sixty_day_slicer(current_date,count):
    #Will get the current date and slice it according to the count of the loop. Each loop will slice 5 days from the current date.
    #This will also output the datetime object into a string that can be used in the API call to Alpha Vantage.
    f_days_ago = ""
    t_days_ago = ""
    if count == 0:
        f_days_ago = str(current_date - timedelta(days=59))
        t_days_ago = str(current_date - timedelta(days=55))
    else:
        f_days_ago = str(current_date - timedelta(days=59-(count*5)))
        t_days_ago = str(current_date - timedelta(days=55-(count*5)))
    alpha_f_days_ago = f_days_ago[0:10].replace("-","")+"T0000"
    alpha_t_days_ago = t_days_ago[0:10].replace("-","")+"T2359"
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
            if ALPHAVANTAGE_Response_dict['feed'][x]["source"] in WHITELIST:
                news_article_object_slices.append(ALPHAVANTAGE_Response_dict['feed'][x])
        time.sleep(1.1)
    return news_article_object_slices, num_articles_ob_per_slice

def News_Article_df_Creator_Stock_i(news_article_feed,ticker):
    news_articles_each_day = []     #List that stores the news articles for each day in the 55 day period.
    num_articles_per_day = []       #List that stores the number of articles for each day in the 55 day period.
    weekend_articles_feed = []      #Stores the articles that fall on 9:30 am friday to 9:30 am monday. The stock market is closed on weekends so we will group these articles together and treat them as one day.
    columns = ['day_num', 'day_of_week', 'start_day_eastern', 'end_day_eastern', 'news_article_object', 'ticker', 'window_hours', 'num_articles', 'num_articles_perhour']
    df = pd.DataFrame(columns=columns)     #Dataframe that stores the news articles for each day and each column is a different piece of information to identify the day, articles, within, and quantities that will be measured for each day.
    num_of_weekend_days = 0
    for y in range(55): #Loops through all 55 days and creates a dataframe with the news articles for each day for stock ticker i.
        news_article_feed_per_day = []  #Stores the articles that fall within the 9:30 am to 9:30 am window for each "day".
        target_date = eastern_now - timedelta(days=55) #brings it back to the first day we want to test in the feed
        target_eastern_datetime = datetime.combine(target_date, datetime_time(9,30), tzinfo=EASTERN) #makes it 9:30 AM on the target date in Eastern Time
        target_utc_datetime_from = target_eastern_datetime.astimezone(timezone.utc) +timedelta(days=(1*y))#Converts the target Eastern datetime to UTC
        target_utc_datetime_to = target_utc_datetime_from + timedelta(days=1) #Adds one day to the target UTC datetime to get the end of the day
        if target_utc_datetime_from.weekday() >= 4:                                            #includes the logic involving the weekend articles.
            num_of_weekend_days+=1
            for x in range(len(news_article_feed)):                               #loops through the entire news article feed from stock i and check to see if it falls within the time range of the weekend articles. If it does, it will append it to the weekend_articles_feed list.
                a_time_pub_str = news_article_feed[x]['time_published']
                article_datetime_obj = datetime(2000,1,1,1,1,1)
                if a_time_pub_str[4:5] == "1":
                    article_datetime_obj = datetime(int(a_time_pub_str[0:4]), int(a_time_pub_str[4:6]),int(a_time_pub_str[6:8]),int(a_time_pub_str[9:11]),int(a_time_pub_str[11:13]),int(a_time_pub_str[13:15]),tzinfo=timezone.utc)
                else:
                    article_datetime_obj = datetime(int(a_time_pub_str[0:4]), int(a_time_pub_str[5:6]),int(a_time_pub_str[6:8]),int(a_time_pub_str[9:11]),int(a_time_pub_str[11:13]),int(a_time_pub_str[13:15]),tzinfo=timezone.utc)
                if target_utc_datetime_from <= article_datetime_obj < target_utc_datetime_to:
                    weekend_articles_feed.append(news_article_feed[x])
            if y == 54: #fail safe for the last day in the loop if it's a weekend day. That way we don't lose the weekend articles that are collected in the weekend_articles_feed list, but dont make it to the else portion of the loop because the loop ends before it can be added to the news_articles_each_day list.
                news_articles_each_day.append(weekend_articles_feed)
                num_articles_per_day.append(len(weekend_articles_feed))
                new_row = pd.DataFrame({
                    'day_num': [y+1-target_utc_datetime_from.weekday()+4],
                    'day_of_week': ['Friday'],
                    'start_day_eastern': [target_utc_datetime_from.astimezone(EASTERN)-timedelta(days=target_utc_datetime_from.astimezone(EASTERN).weekday()-4)],
                    'end_day_eastern': [target_utc_datetime_to.astimezone(EASTERN)],
                    'news_article_object': [weekend_articles_feed],
                    'ticker': [ticker],
                    'window_hours': [24*((target_utc_datetime_from.weekday())-3)],
                    'num_articles': [len(weekend_articles_feed)],})
                df = pd.concat([df,new_row], ignore_index=True)
                weekend_articles_feed = []
                num_of_weekend_days=0
        else: #closes weekend articles and handles weekday article logic.
            if num_of_weekend_days > 0: #if this is greater than 0, that means we have articles from the weekend that need to be added to the news_articles_each_day list and the num_articles_per_day list. This is because the else statement is for the weekdays and if we have articles from the weekend, we need to add them to the lists before we add the weekday articles.
                weekend_articles = weekend_articles_feed.copy()
                news_articles_each_day.append(weekend_articles)
                num_articles_per_day.append(len(weekend_articles))
                new_row = pd.DataFrame({
                    'day_num': [y+1-num_of_weekend_days],
                    'day_of_week': ['Friday'],
                    'start_day_eastern': [target_utc_datetime_from.astimezone(EASTERN)-timedelta(days=3)],
                    'end_day_eastern': [target_utc_datetime_to.astimezone(EASTERN)-timedelta(days=1)],
                    'news_article_object': [weekend_articles],
                    'ticker': [ticker],
                    'window_hours': [num_of_weekend_days*24],
                    'num_articles': [len(weekend_articles_feed)],})
                df = pd.concat([df,new_row], ignore_index=True)
                weekend_articles_feed = []
                num_of_weekend_days=0
            for x in range(len(news_article_feed)): 
                a_time_pub_str = news_article_feed[x]['time_published']
                article_datetime_obj = datetime(2000,1,1,1,1,1)
                if a_time_pub_str[4:5] == "1":
                    article_datetime_obj = datetime(int(a_time_pub_str[0:4]), int(a_time_pub_str[4:6]),int(a_time_pub_str[6:8]),int(a_time_pub_str[9:11]),int(a_time_pub_str[11:13]),int(a_time_pub_str[13:15]),tzinfo=timezone.utc)
                else:
                    article_datetime_obj = datetime(int(a_time_pub_str[0:4]), int(a_time_pub_str[5:6]),int(a_time_pub_str[6:8]),int(a_time_pub_str[9:11]),int(a_time_pub_str[11:13]),int(a_time_pub_str[13:15]),tzinfo=timezone.utc)
                if target_utc_datetime_from <= article_datetime_obj < target_utc_datetime_to:
                    news_article_feed_per_day.append(news_article_feed[x])
            news_articles_each_day.append(news_article_feed_per_day)
            num_articles_per_day.append(len(news_article_feed_per_day))
            new_row = pd.DataFrame({
                'day_num': [y+1],
                'day_of_week': [target_utc_datetime_from.strftime('%A')],
                'start_day_eastern': [target_utc_datetime_from.astimezone(EASTERN)],
                'end_day_eastern': [target_utc_datetime_to.astimezone(EASTERN)],
                'news_article_object': [news_article_feed_per_day],
                'ticker': [ticker],
                'window_hours': [24],
                'num_articles': [len(news_article_feed_per_day)],})
            df = pd.concat([df, new_row], ignore_index=True)
    return df, news_articles_each_day, num_articles_per_day
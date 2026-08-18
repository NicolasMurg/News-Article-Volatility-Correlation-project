08/18/2026
I'm probably going to have to test 5 different stocks and see the statistics on those, i will use the SP500 and i will pick 10
stocks to see what the results are.
I've realized there is a lot of data to process and it will have to be done in chunks due to the limitations of my free API
I've also realized that the quantity of articles may not correlate if there is an equal amount of positive or negative articles, but this lies
in the assumption that a good article cancels out a bad article.
They also have different relevancy scores so that could be a cool statistic to check out.

before i change the layout of my daily reporting section i think im going to test the endpoint for the candles and see if there is any
possible intraday candles that i can get my hands on for free.

news_t is going to be 9:30 am to 9:30am the next day (ex. all the news collected will be from 9:30 am monday to 9:30 am tuesday)
volatility_t+1 is going to be 9:30am to 4:00pm volatility 5 minute intraday candles (ex. it will be 9:30am to 4:30pm tuesday)
news_t_p is going to be 9:30 am to 4:00pm news articles (ex. it is the news that comes out 9:30am to 4:30pm tuesday)

CURRENT GOAL OF PROJECT:
See if there is a correlation between the amount of news comes out the day before to the volatility of the next day, and compare it to the
correlation between the amount of news that comes out during those market hours, for 10 stocks in the sp500. 5 stocks will be
Tech:
NVDA, AAPL, MSFT, AMD, AVGO
and 5 stocks will be
Finance:
JPM, BAC, GS, MS, C

Specifications:
I will be using the close price on the candles for the volatility calculation except for the 9:30 am open price.
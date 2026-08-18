First Goal of the Project:
Get how many news articles were posted for each respective stock in the sp100 from 9:30 am to 9:30am the next day
Find the 5 minute volatility of each respective stock for next day from 9:30 am to 4pm.
Find the correlation between the two variables out of all 100 stocks.

-Assumptions:
I think there will be a slight correlation, but the 5 minute volatility for stocks depend on what industry they're
in and also within the individual stocks themselves. I think it would be better to find the correlation within the stock
on different days of the year, preferably an entire year for each stock.

Second Goal of the project:
Get the 9:30 am to 9:30 am amount of news articles for each of the last 365 days of each respective sp100 stock
Get the 5 minute volatility for each of the last 365 days of each respective sp100 stock, and get the average for
each in the last 365 days.
Find the correlation within each stock.

-Assumptions:
I think there will definitely be a correlation here, there is an issue where every article is not just talking about
the target stock. For example an article might talk about APPL,MSFT, and NVIDIA. Maybe i should make it fractional
per stock in the sp100.

Third Goal of the project:
Get a fractional portion of each article from the # of target stock(always 1) divided by the number of sp100 stocks
mentioned in the article.

-Assumptions:
I have no idea if it will be less or more accurate, but i think with the mean volatility and if there exists a 
correlation I should get the probability of the volatility increasing if the amount of news articles per day is above
a certain threshold.

Fourth Goal of the Project:
Measure the probability of a stock having increased volatility whether or not the number of articles on that day
higher than 50%,75%, and 90% of days. Then average this probability for every stock in the sp100
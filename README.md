# News Article Volume vs. Next-Day Volatility

**Created by Nicolas Murguia** ([@NicolasMurg](https://github.com/NicolasMurg))

This project looks at whether the number of news articles published about a company is correlated with how volatile its stock is the next trading day.

## How it works

1. **News:** Pulls about 60 days of articles for each stock from the Alpha Vantage `NEWS_SENTIMENT` API and keeps a fixed list of consistent sources.
2. **Windows:** Groups articles into 9:30 AM to 9:30 AM Eastern windows. Weekends and market holidays are combined into one longer window, so article counts are measured per hour.
3. **Volatility:** Calculates each trading day's volatility from 5-minute candles from Yahoo Finance.
4. **Comparison:** Pairs each news window with the next trading day's volatility, draws a scatter plot for each stock, and prints each stock's R².

## Stocks

- **Tech:** NVDA, AAPL, MSFT, AMD, AVGO
- **Finance:** JPM, BAC, GS, MS, C

## Files

| File | Purpose |
|---|---|
| `Main.py` | Runs the full analysis |
| `NewsArticleCleaner.py` | Collects articles and groups them into windows |
| `yfinancePipeline.py` | Calculates daily volatility |
| `statistical_analysis.py` | Draws the scatter plots |

## Running it

1. Install the packages:
   ```
   pip install pandas numpy scipy matplotlib requests python-dotenv yfinance tzdata
   ```
2. Create a file named `.env` in the project folder with your own [Alpha Vantage API key](https://www.alphavantage.co/support/#api-key):
   ```
   ALPHAVANTAGE_API_KEY=your_key_here
   ```
3. Run `python Main.py`. A full run makes 120 Alpha Vantage requests (12 per stock).

## Author

Designed and built by Nicolas Murguia. © 2026 Nicolas Murguia.

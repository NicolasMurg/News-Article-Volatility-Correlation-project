import pandas as pd
import numpy as np
import requests
import scipy
import matplotlib
import os
from dotenv import load_dotenv
#Make sure your env file is named ".env"

load_dotenv()   

API_KEY = os.environ["ALPHAVANTAGE_API_KEY"]
print(API_KEY is not None)
Alpha_URL = "https://www.alphavantage.co/query"
parameters = {'function': 'TIME_SERIES_INTRADAY',
              'symbol': ''}
ALPHAVANTAGE_Response = requests.get(Alpha_URL,param = parameters)
print(ALPHAVANTAGE_Response)
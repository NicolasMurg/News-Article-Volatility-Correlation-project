import pandas as pd
import numpy
import requests
import scipy
import matplotlib
import os
from dotenv import load_dotenv
#Make sure your env file is named ".env"
load_dotenv()   

API_KEY = os.environ["FINNHUB_API_KEY"]
print(API_KEY is not None)
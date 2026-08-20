import pandas as pd
import numpy as np
import requests
import scipy
import matplotlib
import os
from dotenv import load_dotenv
import json
import yfinance as yf
from datetime import datetime, timedelta, time,timezone
from zoneinfo import ZoneInfo

local_now = datetime.now().astimezone()
utc_now = local_now.astimezone(timezone.utc)

EASTERN = ZoneInfo("America/New_York")
eastern_now = datetime.now(EASTERN)
utc_now = eastern_now.astimezone(timezone.utc)
print(eastern_now)
print(utc_now)
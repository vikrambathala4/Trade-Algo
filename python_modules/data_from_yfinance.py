import yfinance as yf
import pandas as pd
from datetime import datetime,timedelta
def extract_data(stocks_list,timeframe):
     
     
     start_time = '2012-02-01'
  
     df11=yf.download(stocks_list,interval=timeframe,start = start_time, end = ( datetime.now()+timedelta(days=2)).strftime('%Y-%m-%d'))
     df11_close=df11['Close'].round(2).T
     dropped_rows = df11_close[df11_close.isna().all(axis=1)]
     removal_list=[i.split('.')[0] for i in dropped_rows.index.to_list()]
     df11_close = df11_close.dropna(how='all')
    
     df11_open=df11['Open'].round(2).T
     dropped_rows = df11_open[df11_open.isna().all(axis=1)]
     removal_list=[i.split('.')[0] for i in dropped_rows.index.to_list()]
     df11_open = df11_open.dropna(how='all')
     return df11_close.copy(),df11_open.copy(),removal_list


    
    
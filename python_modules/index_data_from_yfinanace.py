import pandas as pd
import yfinance as yf
from datetime import datetime,timedelta
def extract_index_file(inp):
    if inp =='n500':
        stocks_list='^CRSLDX'
        start_time = '2012-02-01'
        df11=yf.download(stocks_list,interval='1mo',start = start_time, end = (datetime.now() + timedelta(2)).strftime('%Y-%m-%d'))
        df11_close=df11['Close'].round(2).T
        return df11_close
    if inp =='fando':
        inp='n100' #hardcoded because futures has nocmparsion index
        stocks_list='^CNX100'
        start_time = '2012-02-01'
        df11=yf.download(stocks_list,interval='1d',start = start_time, end = (datetime.now() + timedelta(2)).strftime('%Y-%m-%d'))
        df11_close=df11['Close'].round(2).T
        return df11_close
    if inp =='n50':
        stocks_list='^NSEI'
        start_time = '2012-02-01'
        df11=yf.download(stocks_list,interval='1d',start = start_time, end = (datetime.now() + timedelta(2)).strftime('%Y-%m-%d'))
        df11_close=df11['Close'].round(2).T
        return df11_close

    if inp =='nn50':
        stocks_list='^NSMIDCP'
        start_time = '2012-02-01'
        df11=yf.download(stocks_list,interval='1d',start = start_time, end = (datetime.now() + timedelta(2)).strftime('%Y-%m-%d'))
        df11_close=df11['Close'].round(2).T
        return df11_close

    if inp =='n100':
        stocks_list='^CNX100'
        start_time = '2012-02-01'
        df11=yf.download(stocks_list,interval='1d',start = start_time, end = (datetime.now() + timedelta(2)).strftime('%Y-%m-%d'))
        df11_close=df11['Close'].round(2).T
        return df11_close
    else:
        return 0
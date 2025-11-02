import pandas as pd 

from python_modules import creating_monthly_close,rsi_creation_index
def index_montly_rsi_cal(daily_close_monthly_index,rsi_length):
    
    index_rsi_monthly=rsi_creation_index.Rsi_creation.rsi_dataframe_creation(daily_close_monthly_index.copy(),rsi_length)
    return index_rsi_monthly
import pandas as pd
from python_modules import importing_dates,format_dates
def monthly_close_price(daily_close,dates_1M):
    previous_dates_1M=[]
    
    trading_days=daily_close.columns.to_list()[1:]
    
    for ij in range(0,len(dates_1M)):
       
        previous_dates_1M.append(trading_days[trading_days.index(dates_1M[ij])-1])
    
    daily_close_monthly=daily_close[['Stock']+previous_dates_1M[1:]]
   
    daily_close_monthly.columns=['Stock']+dates_1M[:-1]
    return daily_close_monthly.copy()


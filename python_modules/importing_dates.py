import pandas as pd
#inp can be timeframe
def fetch_dates_file(inp):
    if inp =='1M':
        return pd.read_csv('dates_files/dates_1M.csv')['time'].to_list()
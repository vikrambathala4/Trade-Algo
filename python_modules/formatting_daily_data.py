import pandas as pd
import numpy as np
from datetime import datetime
def creating_daily_close_and_52_high_file(df1):  
    df1 = df1.ffill(axis=1)
    df1.columns = df1.columns.strftime("%d-%m-%Y")
    df1.index = df1.index.str.replace('.NS', '', regex=False)
    df1 = df1.replace(0,np.nan).round(2)
    
    # Iterate over columns starting from index 2 and update values based on the previous column
    for j in range(2, df1.shape[1]):
        # Replace 0s in column j with the corresponding values from column j-1
        df1.iloc[:, j] = df1.iloc[:, j].where(df1.iloc[:, j] != 0, df1.iloc[:, j-1])
    
    df1.reset_index(inplace = True)
    df1.rename(columns={'Ticker': 'Stock'}, inplace=True)
    stocks = df1.Stock
    
    # Find n Day High,
    # Create an empty list to store the processed rows
    result_list = []
    
    # Loop through each row (stock) to calculate the 250-day moving average
    for idx, row in df1.iterrows():
        # Calculate the rolling 250-day moving average for the stock's price columns
        row=row.fillna(0)
        rolling_avg = row[1:].fillna(0).rolling(window=250).max()                              #'''Edit Here'''
        
        # Create a new row with the stock name and the rolling averages
        new_row = pd.Series([row['Stock']] + rolling_avg.tolist(), index=df1.columns)
    
        # Append the new row to the result list
        result_list.append(new_row)
    
    # Convert the list of processed rows back to a DataFrame
    df52 = pd.DataFrame(result_list).fillna(0)
    df52.tail()
    
    df1 = df1.drop(['Stock'], axis = 1)                                   # drop first columns of both df to avoid error during operations
    df52 = df52.drop(['Stock'], axis = 1)                                 # drop first columns of both df to avoid error during operations
    df52p = (((df1 - df52) / df52) * 100).round(2)
    df52p.replace([np.inf, -np.inf], -99, inplace=True)
    df1.insert(loc = 0, column = 'Stock', value = stocks)                 # add back the stock column to the both df
    df52.insert(loc = 0, column = 'Stock', value = stocks)
    df52p.insert(loc = 0, column = 'Stock', value = stocks)
    df52p.head()
    return df1,df52p
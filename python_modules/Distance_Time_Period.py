#takes all stocks in rebal and applies first filter as condition distance value less than and greater min and max and sort it by weighted average
import pandas as pd
import numpy as np
from datetime import datetime
from python_modules import calculations_class
def variation_distance_time_period(reb,df52p,trail_date_df,rebal_start_dates,rebal_end_dates,
                                daily_close_with_stock_index_percent,
                             trail_10,trail_20,trail_60,trail_125,dates_1M,trail_10_weight,trail_20_weight,
                                   trail_60_weight,trail_125_weight,ath_pct,distance_value_min,distance_value_max):
    REBALS=reb.columns.to_list()
    multi_trailer_monthly_log_dict_52_distance_time_period={}
    giga_res = pd.DataFrame()
    portfolio = []  
    look_forward_period=1
    skip_forward=0
    for l in range(0,len(REBALS),look_forward_period):
        rebal=REBALS[l]
        # print('##',rebal)
        lst8=list(set(reb[rebal].dropna().to_list()))
        # print(lst8)
        df_rebal_daily =daily_close_with_stock_index_percent.loc[lst8,:]
        df_rebal_daily=df_rebal_daily.reset_index()
        df_rebal_daily.index.name='Date'
        #print(df_rebal_daily)
        #df52p = pd.read_csv(f'52whp_{rebal}.csv')
        #dates_csv = pd.read_csv(f'dates_{rebal}.csv')
        # date = list(dates_csv.iloc[:,0])    
        trail_10_rebal = trail_10.set_index('Stock').loc[lst8,:]
        trail_20_rebal= trail_20.set_index('Stock').loc[lst8,:]
        trail_60_rebal= trail_60.set_index('Stock').loc[lst8,:]
        #print(trail_60_rebal)
        trail_125_rebal= trail_125.set_index('Stock').loc[lst8,:]
        df_52_time_period=trail_date_df.loc[lst8,:]
        date = dates_1M[dates_1M.index(rebal_start_dates[rebal]):dates_1M.index(rebal_end_dates[rebal])+look_forward_period]
        #print(date)
        date_pct = [f"{d} %" for d in date]
        # print(rebal,'\t\t\t',date_pct[-3:])
    
        mega_res = pd.DataFrame()
                                                                                # indices of stocks in portfolio
        for i in range(0,len(date)-skip_forward,look_forward_period+1):#len(date) - skip_forward - look_forward_period - 1):
            #print(date[i])
            # df1 = df_rebal_daily[['Stock']]
            # df1['10 D % chng'] = trail_10_rebal.loc[lst8,date[i]].to_list()
            # df1['20 D % chng'] = trail_20_rebal.loc[lst8,date[i]].to_list()
            # df1['60 D % chng'] = trail_60_rebal.loc[lst8,date[i]].to_list()
            # df1['125 D % chng'] = trail_125_rebal.loc[lst8,date[i]].to_list()
            # df1.fillna(0, inplace = True)                                                       # fill na with 0
            # df1['Weighted Average'] = trail_10_weight * df1.loc[:,'10 D % chng'] + trail_20_weight * df1.loc[:,'20 D % chng'] + trail_60_weight * df1.loc[:,'60 D % chng'] + trail_125_weight * df1.loc[:,'125 D % chng']
    
            # df1['52WH %'] = df52p.set_index('Stock').loc[lst8,date[i]].to_list()                                        # add % away from 52 week high column, for the date of rebalance
            # df1.fillna(-99, inplace = True)
        
            
    
                           # Step 1: Start with Stock column
            df1 = df_rebal_daily[['Stock']]
            
            # Step 2: Create temp_df with % change columns and 52WH%
            temp_df = pd.DataFrame({
                '10 D % chng': trail_10_rebal.loc[lst8, date[i]],
                '20 D % chng': trail_20_rebal.loc[lst8, date[i]],
                '60 D % chng': trail_60_rebal.loc[lst8, date[i]],
                '125 D % chng': trail_125_rebal.loc[lst8, date[i]],
                '52WH %': df52p.set_index('Stock').loc[lst8, date[i]],
                 distance_value_min:df_52_time_period.loc[lst8, date[i]]
            })
            
            # Ensure index matches for joining
            temp_df.index.name = 'Stock'
            
            # Step 3: Join on Stock
            df1 = df1.set_index('Stock').join(temp_df, how='left')
            
            # Step 4: Fill missing values
            df1.fillna(0, inplace=True)
            
            # Step 5: Calculate weighted average of % changes
            df1['Weighted Average'] = (
                trail_10_weight  * df1['10 D % chng'] +
                trail_20_weight  * df1['20 D % chng'] +
                trail_60_weight  * df1['60 D % chng'] +
                trail_125_weight * df1['125 D % chng']
            )
            #print(df1)
            #df1 = df1.sort_values(by='52WH %', ascending=False)                             # sort by % chng in descending order
            target_col = df1.columns[-2]
            target_col2 = df1.columns[-3]
            target_col3 = df1.columns[-1]
            df1['distance_value_bool'] = (
                (df1[target_col] >= distance_value_min) &
                (df1[target_col] <= distance_value_max)&
                (df1[target_col2] >= -ath_pct)&
                (df1[target_col3] >= 0)
            )   # add a column to check if it is within 5% from 52 week high    
            df1 = df1[df1['distance_value_bool'] == True]
            #print(df1)
            #print(lst8)
            #print('@@@@@',df1)
            df1 = df1.sort_values(by = 'Weighted Average', ascending = False)                             # sort by % chng in descending order
            #df1 = df1.head(top_n) # choose only top top_n rows
            #print(df1)
            df1=df1.reset_index()
            buffer = df1['Stock'].to_list()  # store the indices in a variable
            # print(portfolio,buffer)
            #portfolio = calculations_class.Calculations_functions.rebalance(portfolio,buffer,select)
            portfolio=buffer
            # print(portfolio)
            #print(daily_close_with_stock_index_percent)
            #print(df1['Stock'].to_list())
            multi_trailer_monthly_log_dict_52_distance_time_period.update({date[i]:list(portfolio)})
    return calculations_class.Calculations_functions.dict_to_dataframe(multi_trailer_monthly_log_dict_52_distance_time_period)

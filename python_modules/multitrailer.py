import pandas as pd
import numpy as np
from datetime import datetime
from python_modules import calculations_class
class Variations:
    def variation_plain(reb,rebal_start_dates,rebal_end_dates,
                        daily_close_with_stock_index_percent,trail_10,trail_20,
                        trail_60,trail_125,dates_1M,trail_10_weight,trail_20_weight,trail_60_weight,trail_125_weight):
        REBALS=reb.columns.to_list()
        multi_trailer_monthly_log_dict={}
        portfolio = []  
        look_forward_period=1
        skip_forward=0
        for l in range(0,len(REBALS),look_forward_period):
            df1 = pd.DataFrame()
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
        
            date = dates_1M[dates_1M.index(rebal_start_dates[rebal]):dates_1M.index(rebal_end_dates[rebal])+look_forward_period]
            #print(date)
            date_pct = [f"{d} %" for d in date]
            # print(rebal,'\t\t\t',date_pct[-3:])
        
            mega_res = pd.DataFrame()
                                                                                    # indices of stocks in portfolio
            for i in range(0,len(date)-skip_forward,look_forward_period+1):#len(date) - skip_forward - look_forward_period - 1):
                # print(date[i])
                # df1 = pd.DataFrame()
                # df1['Stock']= df_rebal_daily[['Stock']]
                # df1=df1.set_index('Stock')
                # df1['10 D % chng'] = trail_10_rebal.loc[lst8,date[i]]
                # df1['20 D % chng'] = trail_20_rebal.loc[lst8,date[i]]
                # df1['60 D % chng'] = trail_60_rebal.loc[lst8,date[i]]
                # df1['125 D % chng'] = trail_125_rebal.loc[lst8,date[i]]
                # df1.fillna(0, inplace = True)                                                       # fill na with 0
                # df1['Weighted Average'] = trail_10_weight * df1.loc[:,'10 D % chng'] + trail_20_weight * df1.loc[:,'20 D % chng'] + trail_60_weight * df1.loc[:,'60 D % chng'] + trail_125_weight * df1.loc[:,'125 D % chng']
                
                        # Initialize df1 with Stock column set as index
                df1 = df_rebal_daily[['Stock']].copy()
                df1.set_index('Stock', inplace=True)
                
                # Create a temporary DataFrame with all the % change columns
                temp_df = pd.DataFrame({
                    '10 D % chng': trail_10_rebal.loc[lst8, date[i]],
                    '20 D % chng': trail_20_rebal.loc[lst8, date[i]],
                    '60 D % chng': trail_60_rebal.loc[lst8, date[i]],
                    '125 D % chng': trail_125_rebal.loc[lst8, date[i]]
                })
                
                # Make sure temp_df is aligned with df1 by index
                temp_df.index.name = 'Stock'  # To ensure consistent indexing for merging
                
                # Join the temp_df with df1 based on index
                df1 = df1.join(temp_df, how='left')
                
                # Fill missing values with 0
                df1.fillna(0, inplace=True)
                
                # Calculate weighted average
                df1['Weighted Average'] = (
                    trail_10_weight * df1['10 D % chng'] +
                    trail_20_weight * df1['20 D % chng'] +
                    trail_60_weight * df1['60 D % chng'] +
                    trail_125_weight * df1['125 D % chng']
                )
                #print(df1)
                df1=df1.reset_index()
                df1 = df1.sort_values(by = 'Weighted Average', ascending = False)                             # sort by % chng in descending order
                #df1 = df1.head(top_n) # choose only top top_n rows
                # print(df1)
                buffer = df1['Stock'].to_list()  # store the indices in a variable
                # print(portfolio,buffer)
                #portfolio = calculations_class.Calculations_functions.rebalance(portfolio,buffer,select)
                portfolio=buffer
                # print(portfolio)
                #print(daily_close_with_stock_index_percent)
                #print(df1['Stock'].to_list())
                multi_trailer_monthly_log_dict.update({date[i]:list(portfolio)})
        return calculations_class.Calculations_functions.dict_to_dataframe(multi_trailer_monthly_log_dict)

    def variation_52week_drop(reb,df52p,rebal_start_dates,rebal_end_dates,top_n
                              ,daily_close_with_stock_index_percent,trail_10
                           ,trail_20,trail_60,trail_125,dates_1M,trail_10_weight,trail_20_weight,trail_60_weight,trail_125_weight,ath_pct):
        REBALS=reb.columns.to_list()
        multi_trailer_monthly_log_dict_52_drop={}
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
        
            date = dates_1M[dates_1M.index(rebal_start_dates[rebal]):dates_1M.index(rebal_end_dates[rebal])+look_forward_period]
            #print(date)
            date_pct = [f"{d} %" for d in date]
            # print(rebal,'\t\t\t',date_pct[-3:])
        
            mega_res = pd.DataFrame()
                                                                                    # indices of stocks in portfolio
            for i in range(0,len(date)-skip_forward,look_forward_period+1):#len(date) - skip_forward - look_forward_period - 1):
                # print(date[i])
                # df1 = df_rebal_daily[['Stock']]
                # df1['10 D % chng'] = trail_10_rebal.loc[lst8,date[i]]
                # df1['20 D % chng'] = trail_20_rebal.loc[lst8,date[i]]
                # df1['60 D % chng'] = trail_60_rebal.loc[lst8,date[i]]
                # df1['125 D % chng'] = trail_125_rebal.loc[lst8,date[i]]
                # df1.fillna(0, inplace = True)                                                       # fill na with 0
                # #print(df1)
                # #print(df52p.set_index('Stock').loc[lst8,date[i]])
                # df1['52WH %'] = df52p.set_index('Stock').loc[lst8,date[i]]                                       # add % away from 52 week high column, for the date of rebalance
                # # df1['52WH %'] = df52p.loc[lst8, date[i]].values
                # #print(df52p.loc[lst8,date[i]])
                # #df1.fillna(-99, inplace = True)
                # #print(df1)
                # #print(df52p.set_index('Stock').loc[lst8,date[i]])
                # df1['Weighted Average'] = trail_10_weight * df1.loc[:,'10 D % chng'] + trail_20_weight * df1.loc[:,'20 D % chng'] + trail_60_weight * df1.loc[:,'60 D % chng'] + trail_125_weight * df1.loc[:,'125 D % chng']
                # df1 = df1.sort_values(by = 'Weighted Average', ascending = False)                             # sort by % chng in descending order
                # df1 = df1.head(top_n) # choose only top top_n rows
                # print(df1)
                # print('###',df1[df1.columns[-2]])
                # df1[ath_pct] = df1[df1.columns[-2]] > -ath_pct# add a column to check if it is within 5% from 52 week high    
                
                # df1 = df1[df1[ath_pct] == True]
                
                       # Step 1: Start with Stock column
                df1 = df_rebal_daily[['Stock']]
                
                # Step 2: Create temp_df with % change columns and 52WH%
                temp_df = pd.DataFrame({
                    '10 D % chng': trail_10_rebal.loc[lst8, date[i]],
                    '20 D % chng': trail_20_rebal.loc[lst8, date[i]],
                    '60 D % chng': trail_60_rebal.loc[lst8, date[i]],
                    '125 D % chng': trail_125_rebal.loc[lst8, date[i]],
                    '52WH %': df52p.set_index('Stock').loc[lst8, date[i]]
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
                
                # Step 6: Sort stocks by Weighted Average in descending order
                df1 = df1.sort_values(by='Weighted Average', ascending=False)
                # print(df1)
                # Step 7: Keep only top N rows
                df1 = df1.head(top_n)
                
                # Step 8: Add condition column to check if within ath_pct of 52-week high
                df1[ath_pct] = df1[df1.columns[-2]] > -ath_pct
                # print(df1)
                # Step 9: Filter those stocks
                df1 = df1[df1[ath_pct] == True]
        
                
                
                
                df1=df1.reset_index()
                
                buffer = df1['Stock'].to_list()  # store the indices in a variable
                # print(portfolio,buffer)
                #portfolio = calculations_class.Calculations_functions.rebalance(portfolio,buffer,select)
                portfolio=buffer
                # print(portfolio)
                #print(daily_close_with_stock_index_percent)
                #print(df1['Stock'].to_list())
                multi_trailer_monthly_log_dict_52_drop.update({date[i]:list(portfolio)})
        return calculations_class.Calculations_functions.dict_to_dataframe(multi_trailer_monthly_log_dict_52_drop)

    def variation_52week_always(reb,df52p,rebal_start_dates,rebal_end_dates,
                                daily_close_with_stock_index_percent,
                             trail_10,trail_20,trail_60,trail_125,dates_1M,trail_10_weight,trail_20_weight,trail_60_weight,trail_125_weight,ath_pct):
        REBALS=reb.columns.to_list()
        multi_trailer_monthly_log_dict_52_always={}
        giga_res = pd.DataFrame()
        portfolio = []  
        look_forward_period=1
        skip_forward=0
        for l in range(0,len(REBALS),look_forward_period):
            rebal=REBALS[l]
            # print('##',rebal)
            lst8=list(set(reb[rebal].dropna().to_list()))
            #print(lst8)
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
        
            date = dates_1M[dates_1M.index(rebal_start_dates[rebal]):dates_1M.index(rebal_end_dates[rebal])+look_forward_period]
            #print(date)
            date_pct = [f"{d} %" for d in date]
            # print(rebal,'\t\t\t',date_pct[-3:])
        
            mega_res = pd.DataFrame()
                                                                                    # indices of stocks in portfolio
            for i in range(0,len(date)-skip_forward,look_forward_period+1):#len(date) - skip_forward - look_forward_period - 1):
                # print(date[i])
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
                    '52WH %': df52p.set_index('Stock').loc[lst8, date[i]]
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
                df1 = df1.sort_values(by = '52WH %', ascending = False)                             # sort by % chng in descending order
                df1[ath_pct] = df1[df1.columns[-2]] > -ath_pct     # add a column to check if it is within 5% from 52 week high    
                df1 = df1[df1[ath_pct] == True]
                # print('@@@@@',df1)
                df1 = df1.sort_values(by = 'Weighted Average', ascending = False)                             # sort by % chng in descending order
                #df1 = df1.head(top_n) # choose only top top_n rows
                # print(df1)
                df1=df1.reset_index()
                buffer = df1['Stock'].to_list()  # store the indices in a variable
                # print(portfolio,buffer)
                #portfolio = calculations_class.Calculations_functions.rebalance(portfolio,buffer,select)
                portfolio=buffer
                # print(portfolio)
                #print(daily_close_with_stock_index_percent)
                #print(df1['Stock'].to_list())
                multi_trailer_monthly_log_dict_52_always.update({date[i]:list(portfolio)})
        return calculations_class.Calculations_functions.dict_to_dataframe(multi_trailer_monthly_log_dict_52_always)
import pandas as pd
import numpy as np
from collections import defaultdict
from python_modules import calculations_class
class Rsi_filter:
    
    def sorting_rsi_rebal(df25,rsi_df,threshold):
        sorted_df={}
        lst25=df25.columns.to_list()
        for k in range(0,len(lst25)):
            #print(lst25[k])
            stock_list2=df25[lst25[k]].dropna().to_list()
            # print(k)
            sub_list=[]
            for stock2 in stock_list2:
                sub_list.append([rsi_df.loc[stock2,lst25[k-1]],stock2])
            # #print(sub_list)
            # # print(sorted(sub_list)[::-1])
            
            # # sorted_sub_list=(sorted(sub_list)[::-1])#IN ASCENDING ORDER
            # Split the list
            above_or_equal = [x for x in sub_list if x[0] >= threshold]
            below = [x for x in sub_list if x[0] < threshold]
            
            # Sort each group
            above_or_equal_sorted = (sorted(above_or_equal, key=lambda x: x[0]))      # ascending
            below_sorted = sorted(below, key=lambda x: x[0], reverse=True)          # descending
            
            # Combine
            final_sorted_list = above_or_equal_sorted + below_sorted
            
            sorted_sub_list=final_sorted_list.copy()
            #sorted_sub_list=(sorted(sub_list))#IN DESCENDING ORDER
            #print('############',sorted_sub_list)
            second_values = [row[1] for row in sorted_sub_list]
            #print(len(df25[k])-len(second_values))
            #print(second_values+[np.nan]*(len(df25[k])-len(second_values)))
            sorted_df[lst25[k]]=second_values
        return sorted_df
    
    def calculate_rsi_rma_exact(series, length=14):
        
        change = series.diff()
    
        
        gain = change.where(change > 0, 0.0)
        loss = -change.where(change < 0, 0.0)
    
        rsi = pd.Series(index=series.index, dtype=float)
    
        # Find the first valid price index (when stock starts trading)
        first_valid = series.first_valid_index()
        if first_valid is None:
            return rsi  # Entire series is NaN, return NaN RSI
    
        first_valid_pos = series.index.get_loc(first_valid)
        start = first_valid_pos + length
    
        if len(series) <= start:
            # Not enough data to calculate RSI
            return rsi
    
        # Calculate initial average gain/loss over first 'length' periods after stock listing
        avg_gain = gain.iloc[first_valid_pos:start].mean()
        avg_loss = loss.iloc[first_valid_pos:start].mean()
    
        # RSI undefined before stock listing + enough data, so keep NaN there
        for i in range(start, len(series)):
            avg_gain = (avg_gain * (length - 1) + gain.iat[i]) / length
            avg_loss = (avg_loss * (length - 1) + loss.iat[i]) / length
    
            if avg_loss == 0:
                rsi.iat[i] = 100
            else:
                rs = avg_gain / avg_loss
                rsi.iat[i] = 100 - (100 / (1 + rs))

        return rsi
    def rsi_dataframe_creation(df7,rsi_length):
        #return daily_close_monthly
        df7=df7.copy()
        df8=df7.set_index('Stock')
        rsi = df8.apply(lambda x: Rsi_filter.calculate_rsi_rma_exact(x,rsi_length), axis=1)
        rsi.fillna(-99,inplace=True)
        return rsi

    def rsi_filter(reb,daily_close,daily_close_monthly,date,rebal_start_dates,rebal_end_dates,rsi_length,rsi_buy_threshold,rsi_sell_threshold):
        REBALS=reb.columns.to_list()
        buy_stock = defaultdict(list)
        buy_stock_price = defaultdict(list)
        stockwise_buy = defaultdict(list)
        sell_stock = defaultdict(list)
        sell_stock_price = defaultdict(list)
        stockwise_sell = defaultdict(list)
        time_portfolio = {}
        portfolio = []
        df7=daily_close_monthly.copy()
        rsi=Rsi_filter.rsi_dataframe_creation(df7,rsi_length)
        df7=df7.set_index('Stock')
        rsi_cols=rsi.columns.to_list()
        
        for ijk in range(0,len(REBALS)):
            if ijk!=0:
                rebal=REBALS[ijk]
                lst8=reb[rebal].dropna().to_list()
                #print('###',rebal,lst8)
                df =daily_close.set_index('Stock').loc[lst8,:]
                
                #print(df)
                # print(rebal_start_dates[rebal],rebal_end_dates[rebal])
                
                #filter stocks that satisfy buy condition
                buy_condition_stocks = (rsi[REBALS[ijk-1]] > rsi_buy_threshold)
                buy_condition_stocks = buy_condition_stocks[buy_condition_stocks].index.tolist()
    
                sell_condition_stocks= (rsi[REBALS[ijk-1]] < rsi_sell_threshold)
                sell_condition_stocks = sell_condition_stocks[sell_condition_stocks].index.tolist()
                #print(rsi[REBALS[ijk-1]])
                #print(buy_condition_stocks)
                #print(sell_condition_stocks)
                # Portfolio tracking list
                
                
                # Buy stocks
                for stock in buy_condition_stocks:
                    if stock not in portfolio:
                        portfolio.append(stock)
                
                # Sell stocks
                for stock in sell_condition_stocks:
                    if stock in portfolio:
                        portfolio.remove(stock)

                for stock in portfolio.copy():  # use .copy() to safely modify list during iteration
                    if stock not in lst8:
                        portfolio.remove(stock)
                time_portfolio[rebal] = portfolio.copy()
            if ijk==0:
                rebal=REBALS[ijk]
                pre_rebal=rsi_cols[rsi_cols.index(rebal)-1]
                #print(pre_rebal,rsi[pre_rebal])
                lst8=reb[rebal].dropna().to_list()
                #print('###',rebal,lst8)
                df =daily_close.set_index('Stock').loc[lst8,:]
                
                #print(df)
                # print(rebal_start_dates[rebal],rebal_end_dates[rebal])
                
                #filter stocks that satisfy buy condition
                buy_condition_stocks = (rsi[pre_rebal] > rsi_buy_threshold)
                buy_condition_stocks = buy_condition_stocks[buy_condition_stocks].index.tolist()
    
                sell_condition_stocks= (rsi[pre_rebal] < rsi_sell_threshold)
                sell_condition_stocks = sell_condition_stocks[sell_condition_stocks].index.tolist()
                #print(rsi[REBALS[ijk-1]])
                #print(buy_condition_stocks)
                #print(sell_condition_stocks)
                # Portfolio tracking list
                
                
                # Buy stocks
                for stock in buy_condition_stocks:
                    if stock not in portfolio:
                        portfolio.append(stock)
                
                # Sell stocks
                for stock in sell_condition_stocks:
                    if stock in portfolio:
                        portfolio.remove(stock)

                for stock in portfolio.copy():  # use .copy() to safely modify list during iteration
                    if stock not in lst8:
                        portfolio.remove(stock)
                time_portfolio[rebal] = portfolio.copy()
        final_result=calculations_class.Calculations_functions.dict_to_dataframe(time_portfolio)
        sorted_final_df=Rsi_filter.sorting_rsi_rebal(final_result,rsi,rsi_buy_threshold)
        return calculations_class.Calculations_functions.dict_to_dataframe(sorted_final_df)
            
import pandas as pd
from datetime import datetime
import numpy as np
from python_modules import importing_dates,format_dates,index_monthly_rsi_calculation
import matplotlib.pyplot as plt
class Calculations_functions:
    def trail_creation(final_df,look_back):
        # Create a new DataFrame to store the percentage changes
        # Ensure we work only on the numeric columns (skip the 'Stock' column)
        stocks = final_df['Stock']
        prices = final_df.drop(columns=['Stock'])
        
        # Calculate the percentage change using a vectorized operation
        percentage_change = (prices - prices.shift(periods=look_back, axis=1)) / prices.shift(periods=look_back, axis=1) * 100
        # Add the 'Stock' column back to the result
        trail = pd.concat([stocks, percentage_change], axis=1)
        trail.replace([np.inf, -np.inf], 0, inplace=True)
        trail = trail.fillna(np.nan).round(2)
       
        
        return trail

    def calculate_percentage(df1):
        # Calculate the percentage change across columns in a vectorized way
        df_pct_change = (df1.iloc[:, 2:] - df1.iloc[:, 1:-1].values) / df1.iloc[:, 1:-1].values * 100
        
        # Update column names by adding ' %' to indicate percentage
        df_pct_change.columns = [col + ' %' for col in df1.columns[2:]]
        df_pct_change =df_pct_change.round(2)
        # Concatenate the result with the original DataFrame
        df1 = pd.concat([df1, df_pct_change], axis=1)
        
        df1.replace([np.inf, -np.inf], 0, inplace=True)
        df1 = df1.fillna(0).round(2)
        return df1

    def rebalance(m,n,t):                # portfolio_indices, buffer_indices, final_select
        x = set(m)
        y = set(n)
        z = list(x & y)                  # common stocks to be retained in portfolio
        v = list(y - x)                  # remove portfolio stocks from buffer list
        w = [i for i in n if i in v]     # in-order stock updation, set is an unordered data type and mixes the order when type casted 
        #print(z,'\t',w)
        z = *z,*w[:t - len(z)]           # add stocks to portfolio 
        return z                         # portfolio_indices

    # Function to calculate the drawdowns and all 
    def dd(l):
        peaks = []
        lows = []
        dd_time = []
        peak_indices = []
        low_indices = []
    
        prices = l
    
        current_peak = prices[0]
        current_trough = prices[0]
        in_drawdown = False
        drawdown_start_index = 0
        peak_index = 0
    
        for i in range(1, len(prices)):
            price = prices[i]
    
            if price > current_peak:
                # New peak detected
                if in_drawdown:
                    # Record the previous peak, trough, drawdown duration, and their indices
                    peaks.append(current_peak)
                    lows.append(current_trough)
                    dd_time.append(i - drawdown_start_index)
                    peak_indices.append(peak_index)
                    low_indices.append(trough_index)
                    in_drawdown = False
                current_peak = price
                current_trough = price
                peak_index = i  # Update peak index
            else:
                # Price is not higher than current peak
                if not in_drawdown:
                    # Start of a new drawdown
                    in_drawdown = True
                    drawdown_start_index = i - 1
                    current_trough = price
                    trough_index = i  # Initialize trough index
                else:
                    # Continue the drawdown
                    if price < current_trough:
                        current_trough = price
                        trough_index = i  # Update trough index
    
        # Check if there is an ongoing drawdown at the end
        if in_drawdown:
            peaks.append(current_peak)
            lows.append(current_trough)
            dd_time.append(len(prices) - drawdown_start_index)
            peak_indices.append(peak_index)
            low_indices.append(trough_index)
    
    
        #print('Peaks:', peaks, '\n')
        #print('Lows:', lows, '\n')
        #print('Drawdown Durations:', dd_time, '\n')
    
        '''
        plt.figure(figsize=(12, 6))
        plt.plot(prices, label='Price', color='blue')
    
        # Plot peaks
        plt.scatter(peak_indices, [prices[i] for i in peak_indices], color='green', marker='^', label='Peaks')
    
        # Plot lows
        plt.scatter(low_indices, [prices[i] for i in low_indices], color='red', marker='v', label='Lows')
    
    
    
        plt.title('Price Data with Peaks and Lows')
        plt.xlabel('Index')
        plt.ylabel('Price')
        plt.legend()
        plt.grid(True)
        plt.show()
        '''
        df_dd = pd.DataFrame(np.column_stack([peaks, lows, dd_time]), columns=['Peaks', 'Lows', 'DD_Time'])
        i = 1
        df_dd['DD %'] = ((df_dd[df_dd.columns[i]] - df_dd[df_dd.columns[i-1]]) / df_dd[df_dd.columns[i-1]]) * 100
        df_dd
    
        a = df_dd.sort_values(by = 'DD_Time', ascending = False)
        a,a.iloc[0,2]
        b = df_dd.sort_values(by = 'DD %', ascending = True)
        b,round(b.iloc[0,3],2)
    
        # print('Max DD Period',a.iloc[0,2])
        # print('Max DD % ',round(b.iloc[0,3],2))
    
        return a.iloc[0,2] , round(b.iloc[0,3],2) , round(df_dd.iloc[-1,-1],2) , df_dd.iloc[-1,-2] , df_dd.shape[0] , df_dd.median().iloc[3] , df_dd.mean().iloc[3]    # Max DD Period, Max DD % , Current Drawdown, Current Drawdown Period, Number of Drawdown, Median Drawdown, Mean Drawdown

    def calculate_drawdown_area(portfolio_values):
        """
        Calculate the area between the cumulative maximum and portfolio values during drawdowns
        and plot the graph showing these areas.
    
        Parameters:
            portfolio_values (list or pd.Series): Portfolio closing values.
    
        Returns:
            float: Total area between the cumulative maximum and portfolio values during drawdowns.
        """
        # Ensure portfolio values are a pandas Series
        if not isinstance(portfolio_values, pd.Series):
            portfolio_values = pd.Series(portfolio_values)
        
        # Calculate cumulative maximum
        cumulative_max = portfolio_values.cummax()
        
        # Identify drawdown periods
        is_in_drawdown = portfolio_values < cumulative_max
        drawdown_periods = []
        drawdown_start = None
        
        for i, in_drawdown in enumerate(is_in_drawdown):
            if in_drawdown:
                if drawdown_start is None:
                    drawdown_start = i  # Mark the start of a drawdown period
            elif drawdown_start is not None:
                drawdown_periods.append((drawdown_start, i))
                drawdown_start = None
        
        if drawdown_start is not None:
            drawdown_periods.append((drawdown_start, len(portfolio_values)))
        
        # Adjust drawdown periods to include the first day of the fall into drawdown
        adjusted_drawdown_periods = [(start - 1 if start > 0 else start, end) for start, end in drawdown_periods]
    
        # Calculate the area under the curve during drawdowns
        total_area = 0
        for start, end in adjusted_drawdown_periods:
            drawdown_cummax = cumulative_max[start:end+1]
            drawdown_portfolio = portfolio_values[start:end+1]
            total_area += np.trapezoid(drawdown_cummax - drawdown_portfolio, dx=1)
            
        #scaled_down_area = total_area/10000
        logged_area = np.log(total_area)
        sqr_rt_area = (total_area)**(1/2)
       
        # Plotting
        plt.figure(figsize=(10, 6))
        x = np.arange(len(portfolio_values))
    
        # Portfolio values
        plt.plot(x, portfolio_values, label="Portfolio Values", color="blue", marker="o")
    
        # Cumulative max
        plt.plot(x, cumulative_max, label="Cumulative Max", color="green", linestyle="--")
    
        # Highlight the area between the cumulative max and portfolio values during drawdowns
        for start, end in adjusted_drawdown_periods:
            drawdown_x = x[start:end+1]
            drawdown_y1 = cumulative_max[start:end+1]
            drawdown_y2 = portfolio_values[start:end+1]
            plt.fill_between(drawdown_x, drawdown_y1, drawdown_y2, color="red", alpha=0.5, label="Area Between Lines" if start == adjusted_drawdown_periods[0][0] else "")
    
        # Labels and legend
        plt.title("Drawdown Area")
        plt.xlabel("Day")
        plt.ylabel("Portfolio Value")
        plt.legend()
        plt.grid()
        plt.show()
        
        #return round((scaled_down_area),2)
        #return print(f'DD area: {round(total_area, 2)}, \nNatural log of DD area: {round(logged_area, 2)}')
        return round((total_area),2), round((sqr_rt_area),2)

    def dict_to_dataframe(given_dict):
        max_len = max(len(v) for v in given_dict.values())
        for key in given_dict:
            given_dict[key] += [np.nan] * (max_len - len(given_dict[key]))
        out_df=pd.DataFrame(given_dict)
        return out_df
    def new_plotter(mega_res,select):
    
        filtered_list = [item for item in mega_res.columns if not item.startswith('S')]
        
        mega_1 = mega_res.loc[:,filtered_list]
       
        mega_1.columns = mega_1.columns.str.rstrip(' %')
        # mega_1.fillna(0, inplace = True)
        #mega_1.replace(0,np.nan,inplace=True)
        if mega_1.shape[0] != select:
            b = mega_1.shape[0]
            for i in range(select-b):
                mega_1.loc[b+i] = np.nan
        
        mega_1.loc['Sum'] = -99                                 # add a new row named 'Avg'
        mega_1.loc['Daily Value'] = -99                                   # add a new row to calculate portfolio value
        mega_1.iloc[-2,0] = mega_1.iloc[0:-2,0].sum()
        mega_1.iloc[-1,0] = 100 * (1 + mega_1.iloc[-2,0]/100)
        
        for i in range(1,mega_1.shape[1]):
            mega_1.iloc[-2,i] = mega_1.iloc[0:-2,i].sum()  # calculate average for every day
            # if mega_1.iloc[select,i]==float(np.nan):
            #     mega_1.iloc[select,i]=0
            
        mega_1.loc['Sum',:]=mega_1.loc['Sum',:].replace(np.nan,0)
        for i in range(1,mega_1.shape[1]):
            mega_1.iloc[-1,i] = mega_1.iloc[-1,i-1] * (1 + mega_1.iloc[-2,i]/100)        # calculate portfolio value for each day
             
        # mega_1.fillna(0, inplace = True)
        cuurent_down=((mega_1.loc['Daily Value',:].max()-mega_1.loc['Daily Value',:].to_list()[-1])/mega_1.loc['Daily Value',:].max())*100
        #mega_1 = mega_1.dropna()
        mega_1 = mega_1
    
        return mega_1,cuurent_down
        
    def allocation_formatted(df16,temp_max_allocation_per_stock):
    #print('#####',df16)
        
        lst18=df16.iloc[:,0].to_list()
        #print(lst18)
        value18=lst18[-1]
        if value18.split('_')[0]=='Cash':
            #df16=df16.iloc[:-1,:]
            exit_row=df16.iloc[:,:1]
            df16=df16.iloc[:,1:]*(temp_max_allocation_per_stock/100)
            df16=pd.concat([exit_row,df16],axis=1)
        else :
            no_of_stocks=len(lst18)
            value19=100/no_of_stocks
            
            exit_row=df16.iloc[:,:1]
            df16=df16.iloc[:,1:]*(value19/100)
            df16=pd.concat([exit_row,df16],axis=1)
        return df16
    def allocation_cash_formatted(df16,temp_max_allocation_per_stock):
    #print('#####',df16)
    
        lst18=df16.iloc[:,0].to_list()
        #print(lst18)
        value18=lst18[-1]
        if value18.split('_')[0]=='Cash':
            #df16=df16.iloc[:-1,:]
            cash_available=100-float(value18.split('_')[1])
            no_of_stocks=len(lst18)-1
            if no_of_stocks==0:
                no_of_stocks=1
            allocation_determined=cash_available/no_of_stocks
            exit_row=df16.iloc[:,:1]
            df16=df16.iloc[:,1:]*(allocation_determined/100)
            #print(allocation_determined,df16)
            df16=pd.concat([exit_row,df16],axis=1)
        else :
            no_of_stocks=len(lst18)
            value19=100/no_of_stocks
            
            exit_row=df16.iloc[:,:1]
            df16=df16.iloc[:,1:]*(value19/100)
            df16=pd.concat([exit_row,df16],axis=1)
        return df16
    def exposure_control_allocation_formatted(df16,max_allocation_per_stock,cond1,cutoff):
    #print('#####',df16)
    
        lst18=df16.iloc[:,0].to_list()
        #print(lst18)
        value18=lst18[-1]
        if value18.split('_')[0]=='Cash':
            #df16=df16.iloc[:-1,:]
            exit_row=df16.iloc[:,:1]
            df16=df16.iloc[:,1:]*(max_allocation_per_stock/100)
            
            if cond1:
            
                df16=(df16*cutoff)/100
            df16=pd.concat([exit_row,df16],axis=1)
            
        else :
            no_of_stocks=len(lst18)
            value19=100/no_of_stocks
            
            exit_row=df16.iloc[:,:1]
            df16=df16.iloc[:,1:]*(value19/100)
            
            if cond1:
            
                df16=(df16*cutoff)/100
            df16=pd.concat([exit_row,df16],axis=1)
       
        
            
        return df16
    def exposure_control_creating_plotter_result(log_file,dates_1M,text,daily_close_with_stock_index_percent,select,max_allocation_per_stock,index_file,index_file_monthly,rsi_length_index,rsi_cutoff_thresold,cutoff_percentage):
       
        intersection=log_file.copy()
        intersection=intersection.replace(0,np.nan)
        colo = intersection.columns.to_list()
        colo.append(dates_1M[-1])
        index_rsi_monthly=index_monthly_rsi_calculation.index_montly_rsi_cal(index_file_monthly,rsi_length_index)
        #print(colo)
        #print(intersection)
        mega_res = pd.DataFrame()
        mega_res_formatted=pd.DataFrame()
        
        portfolio_stocks_rebalanced=[]
        
        
        for i in range(len(intersection.columns.to_list())):
            portfolio_stocks = list(intersection.loc[:,colo[i]].dropna())
            condition_check=index_rsi_monthly[dates_1M[dates_1M.index(colo[i])-1]].to_list()[0]<rsi_cutoff_thresold
            print(colo[i],dates_1M[dates_1M.index(colo[i])-1],index_rsi_monthly[dates_1M[dates_1M.index(colo[i])-1]].to_list()[0],condition_check)
            #print(colo[i])
            #print(portfolio_stocks)
            portfolio_stocks_top=portfolio_stocks[:select]
            #portfolio_stocks_top=portfolio_stocks[:]
            #portfolio_stocks_rebalanced=rebalance(portfolio_stocks_rebalanced,portfolio_stocks_top,select)
            portfolio_stocks_rebalanced=portfolio_stocks_top[:select]
            #print(portfolio_stocks_rebalanced)
            intersection_df = daily_close_with_stock_index_percent.loc[portfolio_stocks_rebalanced,f'{colo[i]} %':f'{colo[i+1]} %']
            intersection_df.index.name=f'Stock_{colo[i]}%'
            # Create a function to limit max number of stocks in portfolio and to limit maximum allocation per stock
            #print(intersection_df)
            temp_max_allocation_per_stock=max_allocation_per_stock
            if condition_check:
                temp_max_allocation_per_stock=max_allocation_per_stock*(cutoff_percentage/100)
            print(temp_max_allocation_per_stock)
            if len(intersection_df)!=0:
                if (100//intersection_df.shape[0]) > temp_max_allocation_per_stock or condition_check:
                    
                    #print('Small portfolio', intersection_df.shape[0])
                    k =(100-(temp_max_allocation_per_stock * intersection_df.shape[0]))
                    if condition_check:
                        print(temp_max_allocation_per_stock * intersection_df.shape[0],(temp_max_allocation_per_stock * intersection_df.shape[0])<=(cutoff_percentage))
                        if (temp_max_allocation_per_stock * intersection_df.shape[0])<=(cutoff_percentage):
                            k =((100-cutoff_percentage)+((cutoff_percentage)-(temp_max_allocation_per_stock * intersection_df.shape[0])))
                        else:
                            k =(100-cutoff_percentage)
                    intersection_df.loc[f'Cash_{k}'] = 0
                    # print(df,'\n\n\n\n')
                #print(intersection_df)
                    intersection_df = intersection_df.drop(intersection_df.columns[0], axis = 1)
                    intersection_df.reset_index(inplace=True)
                    
                    #print(mega_res)
                else:
                    intersection_df = intersection_df.drop(intersection_df.columns[0], axis = 1)
                    intersection_df.reset_index(inplace=True)
                    
                    #print(mega_res)
            else :
            
                intersection_df.loc[f'Cash_{100}'] = 0
                    # print(df,'\n\n\n\n')
                #print(intersection_df)
                intersection_df = intersection_df.drop(intersection_df.columns[0], axis = 1)
                intersection_df.reset_index(inplace=True)
            # intersection_df_formatted=Calculations_functions.exposure_control_allocation_formatted(intersection_df,max_allocation_per_stock,condition_check,cutoff_percentage)  
            intersection_df_formatted=Calculations_functions.allocation_cash_formatted(intersection_df,temp_max_allocation_per_stock)
            #mega_res = pd.concat([mega_res,intersection_df], axis=1)#, join='inner')
            mega_res_formatted=pd.concat([mega_res_formatted,intersection_df_formatted], axis=1)#, join='inner')
            #print('#############################')
            #print(intersection_df)
            #print('##',intersection_df_formatted)
        #print(mega_res)
            # break
        #mega_res.to_csv(f'{text}_stocks.csv')
        
        #giga_1 = plotter(mega_res)
        #giga_1.to_csv(f'{text}_plot.csv')
        giga_1_formatted,current_down = Calculations_functions.new_plotter(mega_res_formatted,select)
        #print(mega_res_formatted)
        #giga_1_formatted.to_csv(f'{text}_plot_formatted.csv')
        l = giga_1_formatted.loc['Daily Value']
        #print(l)
        n = len(giga_1_formatted.columns)/250
        #print(n)
        #print(l[-1]/100)
        #print((1/n) -1)
        cagr = (((l[-1]/100) ** (1/n) -1)*100).round(2)
        a,b,c,d,e,f,g =  Calculations_functions.dd(l)
        a,b,c,d,e,f,g,cagr
        print(f'{text} Variation')
        print(n)
        print(f'Max DD Period : {a} \nMax DD % : {b} \nCurrent Drawdown : {c} \nCurrent Drawdown Period : {d} \nNumber of Drawdowns : {e} \nMedian Drawdown : {f} \nMean Drawdown : {g} \nCAGR : {cagr}\nCalmar : {cagr*-1/b}\n')
        giga_1_formatted
        dd_area, sq_dd_area = Calculations_functions.calculate_drawdown_area(l)
        dd_area, sq_dd_area
        #return text,a,b,c,d,e,f,g,cagr,cagr*-1/b,current_down
        return [mega_res_formatted,giga_1_formatted,text,a,b,c,d,e,f,g,cagr,cagr*-1/b,current_down]

    def exposure_control_52week_creating_plotter_result(log_file,dates_1M,text,daily_close_with_stock_index_percent,select,max_allocation_per_stock,index_file,index_file_52,percent_52,cutoff_percentage):
        
        intersection=log_file.copy()
        intersection=intersection.replace(0,np.nan)
        colo = intersection.columns.to_list()
        colo.append(dates_1M[-1])
        #index_rsi_monthly=index_monthly_rsi_calculation.index_montly_rsi_cal(index_file_monthly,rsi_length_index)
        #print(colo)
        #print(intersection)
        mega_res = pd.DataFrame()
        mega_res_formatted=pd.DataFrame()
        
        portfolio_stocks_rebalanced=[]
        
        
        for i in range(len(intersection.columns.to_list())):
            portfolio_stocks = list(intersection.loc[:,colo[i]].dropna())
            
            condition_check=index_file_52[colo[i]].to_list()[0]<-percent_52
            #print(colo[i],index_file_52[colo[i]].to_list()[0],condition_check)
            
            print(colo[i],condition_check)
            #print(colo[i])
            #print(portfolio_stocks)
            portfolio_stocks_top=portfolio_stocks[:select]
            #portfolio_stocks_top=portfolio_stocks[:]
            #portfolio_stocks_rebalanced=rebalance(portfolio_stocks_rebalanced,portfolio_stocks_top,select)
            portfolio_stocks_rebalanced=portfolio_stocks_top[:select]
            #print(portfolio_stocks_rebalanced)
            intersection_df = daily_close_with_stock_index_percent.loc[portfolio_stocks_rebalanced,f'{colo[i]} %':f'{colo[i+1]} %']
            intersection_df.index.name=f'Stock_{colo[i]}%'
            # Create a function to limit max number of stocks in portfolio and to limit maximum allocation per stock
            #print(intersection_df)
            temp_max_allocation_per_stock=max_allocation_per_stock
            if condition_check:
                temp_max_allocation_per_stock=max_allocation_per_stock*(cutoff_percentage/100)
             
            if len(intersection_df)!=0:
                if (100//intersection_df.shape[0]) > temp_max_allocation_per_stock or condition_check:
                    
                    k =(100-(temp_max_allocation_per_stock * intersection_df.shape[0]))
                    if condition_check:
                        print(temp_max_allocation_per_stock * intersection_df.shape[0],(temp_max_allocation_per_stock * intersection_df.shape[0])<=(cutoff_percentage))
                        if (temp_max_allocation_per_stock * intersection_df.shape[0])<=(cutoff_percentage):
                            k =((100-cutoff_percentage)+((cutoff_percentage)-(temp_max_allocation_per_stock * intersection_df.shape[0])))
                        else:
                            k =(100-cutoff_percentage)
                    intersection_df.loc[f'Cash_{k}'] = 0
                    # print(df,'\n\n\n\n')
                #print(intersection_df)
                    intersection_df = intersection_df.drop(intersection_df.columns[0], axis = 1)
                    intersection_df.reset_index(inplace=True)
                    
                    #print(mega_res)
                else:
                    intersection_df = intersection_df.drop(intersection_df.columns[0], axis = 1)
                    intersection_df.reset_index(inplace=True)
                    
                    #print(mega_res)
            else :
            
                intersection_df.loc[f'Cash_{100}'] = 0
                    # print(df,'\n\n\n\n')
                #print(intersection_df)
                intersection_df = intersection_df.drop(intersection_df.columns[0], axis = 1)
                intersection_df.reset_index(inplace=True)
            # intersection_df_formatted=Calculations_functions.allocation_cash_formatted(intersection_df.copy(),max_allocation_per_stock,condition_check,cutoff_percentage) 
            intersection_df_formatted=Calculations_functions.allocation_cash_formatted(intersection_df,temp_max_allocation_per_stock)
            #mega_res = pd.concat([mega_res,intersection_df], axis=1)#, join='inner')
            mega_res_formatted=pd.concat([mega_res_formatted,intersection_df_formatted], axis=1)#, join='inner')
            #print('#############################')
            #print(intersection_df)
            #print('##',intersection_df_formatted)
        #print(mega_res)
            # break
        #mega_res.to_csv(f'{text}_stocks.csv')
        
        #giga_1 = plotter(mega_res)
        #giga_1.to_csv(f'{text}_plot.csv')
        giga_1_formatted,current_down = Calculations_functions.new_plotter(mega_res_formatted,select)
        #print(mega_res_formatted)
        #giga_1_formatted.to_csv(f'{text}_plot_formatted.csv')
        l = giga_1_formatted.loc['Daily Value']
        #print(l)
        n = len(giga_1_formatted.columns)/250
        #print(n)
        #print(l[-1]/100)
        #print((1/n) -1)
        cagr = (((l[-1]/100) ** (1/n) -1)*100).round(2)
        a,b,c,d,e,f,g =  Calculations_functions.dd(l)
        a,b,c,d,e,f,g,cagr
        print(f'{text} Variation')
        print(n)
        print(f'Max DD Period : {a} \nMax DD % : {b} \nCurrent Drawdown : {c} \nCurrent Drawdown Period : {d} \nNumber of Drawdowns : {e} \nMedian Drawdown : {f} \nMean Drawdown : {g} \nCAGR : {cagr}\nCalmar : {cagr*-1/b}\n')
        giga_1_formatted
        dd_area, sq_dd_area = Calculations_functions.calculate_drawdown_area(l)
        dd_area, sq_dd_area
        #return text,a,b,c,d,e,f,g,cagr,cagr*-1/b,current_down
        return [mega_res_formatted,giga_1_formatted,text,a,b,c,d,e,f,g,cagr,cagr*-1/b,current_down]
    def creating_plotter_result(log_file,dates_1M,text,daily_close_with_stock_index_percent,select,max_allocation_per_stock):
        
        intersection=log_file.copy()
        intersection=intersection.replace(0,np.nan)
        colo = intersection.columns.to_list()
        colo.append(dates_1M[-1])
        #print(colo)
        #print(intersection)
        mega_res = pd.DataFrame()
        mega_res_formatted=pd.DataFrame()
        
        portfolio_stocks_rebalanced=[]
        
        
        for i in range(len(intersection.columns.to_list())):
            portfolio_stocks = list(intersection.loc[:,colo[i]].dropna())
            #print(colo[i])
            #print(portfolio_stocks)
            portfolio_stocks_top=portfolio_stocks[:select]
            #portfolio_stocks_top=portfolio_stocks[:]
            #portfolio_stocks_rebalanced=rebalance(portfolio_stocks_rebalanced,portfolio_stocks_top,select)
            portfolio_stocks_rebalanced=portfolio_stocks_top[:select]
            #print(portfolio_stocks_rebalanced)
            intersection_df = daily_close_with_stock_index_percent.loc[portfolio_stocks_rebalanced,f'{colo[i]} %':f'{colo[i+1]} %']
            intersection_df.index.name=f'Stock_{colo[i]}%'
            # Create a function to limit max number of stocks in portfolio and to limit maximum allocation per stock
            #print(intersection_df)
            if len(intersection_df)!=0:
                if (100//intersection_df.shape[0]) > max_allocation_per_stock:
                    #print('Small portfolio', intersection_df.shape[0])
                    k =(100-(max_allocation_per_stock * intersection_df.shape[0]))
                    intersection_df.loc[f'Cash_{k}'] = 0
                    # print(df,'\n\n\n\n')
                #print(intersection_df)
                    intersection_df = intersection_df.drop(intersection_df.columns[0], axis = 1)
                    intersection_df.reset_index(inplace=True)
                    
                    #print(mega_res)
                else:
                    intersection_df = intersection_df.drop(intersection_df.columns[0], axis = 1)
                    intersection_df.reset_index(inplace=True)
                    
                    #print(mega_res)
            else :
            
                intersection_df.loc[f'Cash_{100}'] = 0
                    # print(df,'\n\n\n\n')
                #print(intersection_df)
                intersection_df = intersection_df.drop(intersection_df.columns[0], axis = 1)
                intersection_df.reset_index(inplace=True)
            intersection_df_formatted=Calculations_functions.allocation_formatted(intersection_df,max_allocation_per_stock)  
            #mega_res = pd.concat([mega_res,intersection_df], axis=1)#, join='inner')
            mega_res_formatted=pd.concat([mega_res_formatted,intersection_df_formatted], axis=1)#, join='inner')
            #print('#############################')
            #print(intersection_df)
            #print('##',intersection_df_formatted)
        #print(mega_res)
            # break
        #mega_res.to_csv(f'{text}_stocks.csv')
        
        #giga_1 = plotter(mega_res)
        #giga_1.to_csv(f'{text}_plot.csv')
        giga_1_formatted,current_down = Calculations_functions.new_plotter(mega_res_formatted,select)
        #print(mega_res_formatted)
        #giga_1_formatted.to_csv(f'{text}_plot_formatted.csv')
        l = giga_1_formatted.loc['Daily Value']
        #print(l)
        n = len(giga_1_formatted.columns)/250
        #print(n)
        #print(l[-1]/100)
        #print((1/n) -1)
        cagr = (((l[-1]/100) ** (1/n) -1)*100).round(2)
        a,b,c,d,e,f,g =  Calculations_functions.dd(l)
        a,b,c,d,e,f,g,cagr
        print(f'{text} Variation')
        print(n)
        print(f'Max DD Period : {a} \nMax DD % : {b} \nCurrent Drawdown : {c} \nCurrent Drawdown Period : {d} \nNumber of Drawdowns : {e} \nMedian Drawdown : {f} \nMean Drawdown : {g} \nCAGR : {cagr}\nCalmar : {cagr*-1/b}\n')
        giga_1_formatted
        dd_area, sq_dd_area = Calculations_functions.calculate_drawdown_area(l)
        dd_area, sq_dd_area
        #return text,a,b,c,d,e,f,g,cagr,cagr*-1/b,current_down
        return [mega_res_formatted,giga_1_formatted,text,a,b,c,d,e,f,g,cagr,cagr*-1/b,current_down]
import pandas as pd
import os
from itertools import zip_longest
import numpy as np
from datetime import datetime,timedelta
from python_modules import format_dates,importing_dates,selecting_index,df_columns_to_ddmmyyyy

def finding_nearest_backwards(df12,date_string):
    date_object = datetime.strptime(date_string, "%d-%m-%Y")
    date=date_object.strftime('%b %Y')
    #print(date)
    try:
        return df12[date].to_list()
    except KeyError:
        return []

        
def create_rebal(df13,dates_1M,five_year_profit,three_year_profit,five_year_sales,three_year_sales):
    
    df_three_cagr_profit=pd.read_csv('cagr_data_of_profit_and_sales/Three_year_cagr_profit.csv',index_col=0)
    df_five_cagr_profit=pd.read_csv('cagr_data_of_profit_and_sales/Five_year_cagr_profit.csv',index_col=0)
    df_three_cagr_sales=pd.read_csv('cagr_data_of_profit_and_sales/Three_year_cagr_sales.csv',index_col=0)
    df_five_cagr_sales=pd.read_csv('cagr_data_of_profit_and_sales/Five_year_cagr_sales.csv',index_col=0)
    all_dates=df_three_cagr_profit.columns.to_list()

    main_dict={}
    for date in all_dates:
        main_stock_list=[]
        try:
            cagr5 = df_five_cagr_profit[date].astype(float)
            cagr3 = df_three_cagr_profit[date].astype(float)
            sales5=df_five_cagr_sales[date].astype(float)
            sales3=df_three_cagr_sales[date].astype(float)
            condition = (cagr5 > five_year_profit) & (cagr3 > three_year_profit)&(sales5 > five_year_sales) & (sales3 > three_year_sales)
            #print(f"{date} - Index where cagr5 >= {five_year_profit} and cagr3 >={three_year_profit}  sales5 >= {five_year_sales} and sales3 >={three_year_sales} :")
            res5=pd.DataFrame(condition)
            #print(res5.columns.to_list()[0])
            res6=res5[res5[res5.columns.to_list()[0]] ==True]
            #print(res6.index.to_list())
            #print(df_five_cagr_profit.index[condition].tolist(),df_three_cagr_profit.index[condition].tolist())
    
            stock_list=res6.index.tolist()
            
            for s in stock_list:
                if s is not None:
                    main_stock_list.append(s) 
            #print(pd.Series(data=main_stock_list))
            main_dict.update({date:pd.Series(data=main_stock_list)})
        except Exception as e:
            continue
            #print(f"Error on {date}: {e}")



    
    final_df=pd.DataFrame(main_dict)
    
    
    
    dates_1M=dates_1M[63:-1]
   
    
    final_rebal_df=pd.DataFrame(columns=dates_1M)
 
    for date_string in dates_1M:
    
        value4=finding_nearest_backwards(final_df,date_string)
        if len(value4)>0:
            final_rebal_df[date_string]=value4

    
    
    data = {}
    lst5 = []
    skip_dict={}
    
    for date in final_rebal_df.columns:
        # whenever you hit March, reset lst5
        #print(date)
        date_value=date.split('-')[1]
        
            
        if date_value == '03':
            lst5 = []
        # extend your running list
        lst5.extend(final_rebal_df[date].dropna().tolist())
        # store a *copy* of the current running list under this column name
        key_to_update = str((int(date_value)+3))
        if key_to_update=='13':
            key_to_update='1'
        if key_to_update=='14':
            key_to_update='2'
        if key_to_update=='15':
            key_to_update='3'
        #print(f"Updating skip_dict[{key_to_update}] with {lst5}")
        skip_dict[key_to_update] = lst5.copy()
        #print('##',lst5)
        #print(skip_dict)
        
        try:
            lst6=df13[date].dropna().to_list()
        except KeyError:
            lst6=[]
        lst7=(skip_dict.get(str(int(date_value))))
        #print(lst7)
        if lst7!=None:
            intersection = []
            for item in lst7:
                if item in lst6 and item not in intersection:
                    intersection.append(item)
            #print(intersection)
            data[date] = intersection.copy()
        else:
            intersection=[]
            #print(intersection)
            data[date] = intersection.copy()
    # ✅ Pad all lists to the same length with NaN
    max_len = max(len(v) for v in data.values())
    for key in data:
        data[key] += [np.nan] * (max_len - len(data[key]))
   
    # shorter lists will be NaN-padded
    result_df = pd.DataFrame.from_dict(data, orient='columns')

    return result_df.iloc[:,3:]

def create_rebal_only_3years(df13,dates_1M,three_year_profit,three_year_sales):
    
    df_three_cagr_profit=pd.read_csv('cagr_data_of_profit_and_sales/Three_year_cagr_profit.csv',index_col=0)
  
    df_three_cagr_sales=pd.read_csv('cagr_data_of_profit_and_sales/Three_year_cagr_sales.csv',index_col=0)

    all_dates=df_three_cagr_profit.columns.to_list()

    main_dict={}
    for date in all_dates:
        main_stock_list=[]
        try:
            
            cagr3 = df_three_cagr_profit[date].astype(float)
            
            sales3=df_three_cagr_sales[date].astype(float)
            condition =  (cagr3 > three_year_profit) & (sales3 > three_year_sales)
            #print(f"{date} - Index where cagr5 >= {five_year_profit} and cagr3 >={three_year_profit}  sales5 >= {five_year_sales} and sales3 >={three_year_sales} :")
            res5=pd.DataFrame(condition)
            #print(res5.columns.to_list()[0])
            res6=res5[res5[res5.columns.to_list()[0]] ==True]
            #print(res6.index.to_list())
            #print(df_five_cagr_profit.index[condition].tolist(),df_three_cagr_profit.index[condition].tolist())
    
            stock_list=res6.index.tolist()
            
            for s in stock_list:
                if s is not None:
                    main_stock_list.append(s) 
            #print(pd.Series(data=main_stock_list))
            main_dict.update({date:pd.Series(data=main_stock_list)})
        except Exception as e:
            continue
            #print(f"Error on {date}: {e}")



    
    final_df=pd.DataFrame(main_dict)
    
    
   
    dates_1M=dates_1M[63:-1]
    
    
    final_rebal_df=pd.DataFrame(columns=dates_1M)
 
    for date_string in dates_1M:
    
        value4=finding_nearest_backwards(final_df,date_string)
        if len(value4)>0:
            final_rebal_df[date_string]=value4

    
    
    data = {}
    lst5 = []
    skip_dict={}
    
    for date in final_rebal_df.columns:
        # whenever you hit March, reset lst5
        #print(date)
        date_value=date.split('-')[1]
        
            
        if date_value == '03':
            lst5 = []
        # extend your running list
        lst5.extend(final_rebal_df[date].dropna().tolist())
        # store a *copy* of the current running list under this column name
        key_to_update = str((int(date_value)+3))
        if key_to_update=='13':
            key_to_update='1'
        if key_to_update=='14':
            key_to_update='2'
        if key_to_update=='15':
            key_to_update='3'
        #print(f"Updating skip_dict[{key_to_update}] with {lst5}")
        skip_dict[key_to_update] = lst5.copy()
        #print('##',lst5)
        #print(skip_dict)
        try:
            lst6=df13[date].dropna().to_list()
        except KeyError:
            lst6=[]
            
        lst7=(skip_dict.get(str(int(date_value))))
        #print(lst7)
        if lst7!=None:
            intersection = []
            for item in lst7:
                if item in lst6 and item not in intersection:
                    intersection.append(item)
            #print(intersection)
            data[date] = intersection.copy()
        else:
            intersection=[]
            #print(intersection)
            data[date] = intersection.copy()
    # ✅ Pad all lists to the same length with NaN
    max_len = max(len(v) for v in data.values())
    for key in data:
        data[key] += [np.nan] * (max_len - len(data[key]))
   
    # shorter lists will be NaN-padded
    result_df = pd.DataFrame.from_dict(data, orient='columns')

    return result_df.iloc[:,3:]
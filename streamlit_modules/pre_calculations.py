
from python_modules import selecting_index,df_columns_to_ddmmyyyy,importing_dates,format_dates,fetching_rebals,extracting_stocks,data_from_yfinance,rebal_dict_creation,selection
from python_modules import formatting_daily_data,calculations_class,distance_period_calculation,multitrailer,Distance_Time_Period,creating_rebal_from_cagr_of_ps,creating_monthly_close,Rsi_filter2,fetching_index_file
import streamlit as st
import pandas as pd
import numpy as np
def run_prerequisite_calculations(idx_inp):
    if idx_inp=='N500':
        INDEX='n500'
        index_file_name='^CRSLDX'
    if idx_inp=='N100':
        INDEX='n100'
        index_file_name='^CNX100'
    if idx_inp=='NN50':
        INDEX='nn50'
        index_file_name='^NSMIDCP'
    if idx_inp=='N50':
        INDEX='n50'
        index_file_name='^NSEI'
    if idx_inp=='FUTURES':
        INDEX='fando'
        index_file_name='^CRSLDX'
    st.write("🔄 Running prerequisite calculations...")
    
    st.write("🔄 Fetching Index Stock")
    reb=selecting_index.choosing_index(INDEX)
    reb=df_columns_to_ddmmyyyy.convert_df_to_ddmmyyyy(reb)
    #index_file=fetching_index_file.fetch_file(INDEX)
    
    st.write("🔄 Downloading Trading Data")
    stocks=extracting_stocks.create_stock_list(reb,INDEX)
    stocks=stocks[:]
    data_df_close,data_df_open,removal_list=data_from_yfinance.extract_data(stocks,'1d')
    reb=reb.replace(removal_list,np.nan)
    
    st.write("🔄 Fetching Dates")
    dates_1M=importing_dates.fetch_dates_file('1M') # for 1month ='1M'
    dates_1M=format_dates.format_list_datetime(dates_1M)
    
    last_trading_day=data_df_close.columns.to_list()[-1]
    data_df_close=data_df_close.loc[:,:last_trading_day]
    
    cutted_dates_1M=[]
    for i in range(0,len(dates_1M)):
    
        if pd.to_datetime(dates_1M[i],format="%d-%m-%Y")==last_trading_day:
            cutted_dates_1M=dates_1M[:i+1]+[last_trading_day.strftime("%d-%m-%Y")]
            break
        if pd.to_datetime(dates_1M[i],format="%d-%m-%Y")>last_trading_day:
            cutted_dates_1M=dates_1M[:i]+[last_trading_day.strftime("%d-%m-%Y")]
            break
    dates_1M=cutted_dates_1M
   
    reb=reb.loc[:,:cutted_dates_1M[-2]]
    
    REBALS=fetching_rebals.fetch_rebal_from_df(reb)
    
   
    rebal_start_dates,rebal_end_dates=rebal_dict_creation.rebal_dicts(REBALS,dates_1M)
    
    st.write("🔄 Calculating  52 week data")
    daily_close,df52p=formatting_daily_data.creating_daily_close_and_52_high_file(data_df_close.copy())
    
    index_file=pd.DataFrame(daily_close.set_index('Stock').loc[index_file_name,:]).T.reset_index().rename(columns={'index':'Stock'})
    index_file_52=pd.DataFrame(df52p.set_index('Stock').loc[index_file_name,:]).T.reset_index().rename(columns={'index':'Stock'})
    daily_open,df52p_open=formatting_daily_data.creating_daily_close_and_52_high_file(data_df_open.copy())
    daily_close_monthly=creating_monthly_close.monthly_close_price(daily_close.copy(),dates_1M.copy())
    daily_close_with_stock_index_percent=calculations_class.Calculations_functions.calculate_percentage(daily_close.set_index('Stock'))
    daily_close_monthly_index=pd.DataFrame(daily_close_monthly.set_index('Stock').loc[index_file_name,:]).T.reset_index().rename(columns={'index':'Stock'})
    st.write("🔄 Calculating  Trail Files")
    trail_10=calculations_class.Calculations_functions.trail_creation(daily_close,10)
    trail_20=calculations_class.Calculations_functions.trail_creation(daily_close,20)
    trail_60=calculations_class.Calculations_functions.trail_creation(daily_close,60)
    trail_125=calculations_class.Calculations_functions.trail_creation(daily_close,125)
    trail_250=calculations_class.Calculations_functions.trail_creation(daily_close,250)

    st.write("🔄 Calculating  Distance Period")
    dft = df52p.set_index('Stock') 
    trail_date_df=distance_period_calculation.main(dft)
    st.write("🔄 Prerequisite Calculations Sucessfull")
    
    return True,reb.copy(),dates_1M.copy(),rebal_start_dates,rebal_end_dates,daily_close.copy(),df52p.copy(),daily_close_monthly.copy(),daily_close_with_stock_index_percent.copy(),trail_10.copy(),trail_20.copy(),trail_60.copy(),trail_125.copy(),trail_250.copy(),trail_date_df.copy(),index_file.copy(),daily_close_monthly_index.copy(),index_file_52.copy()
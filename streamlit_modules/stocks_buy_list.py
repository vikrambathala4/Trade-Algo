import pandas as pd
import numpy as np
import streamlit as st

def calculate_allocation_latest_rebal(res,mega_res_formatted):
    latest_rebal=res.columns.to_list()[-1]
    stocks_extracted=mega_res_formatted[f'Stock_{latest_rebal}%' ].dropna().to_list()
    
    if stocks_extracted[-1].split('_')[0]=='Cash':
        cash_available_to_alloct=100-float(stocks_extracted[-1].split('_')[1])
        if cash_available_to_alloct==0:
            
            return [0,0]
        else:
            no_of_stocks=len(stocks_extracted)-1
            allocation_to_each_stock=cash_available_to_alloct/no_of_stocks
            
            return [allocation_to_each_stock,2]
    else:
        cash_available_to_alloct=100
        no_of_stocks=len(stocks_extracted)
        allocation_to_each_stock=cash_available_to_alloct/no_of_stocks
        
        return [allocation_to_each_stock,1]
def calculate_allocation_initial_capital(initial_capital,res,mega_res_formatted,daily_close_with_stock_index_percent):
    max_alloction,flag=calculate_allocation_latest_rebal(res,mega_res_formatted)
    latest_rebal=res.columns.to_list()[-1]
    st.write(f'Portfolio For {latest_rebal}')
    stocks_extracted=mega_res_formatted[f'Stock_{latest_rebal}%' ].dropna().to_list()
    if flag==0:
        st.write('NO STOCKS IN THIS REBALANCE')
    elif flag==1:
        for stock in stocks_extracted:
            
            allocated_amount=initial_capital*(max_alloction/100)
            
            close_price_of_stock=daily_close_with_stock_index_percent.loc[stock,latest_rebal]
            lot_to_buy=round(allocated_amount/close_price_of_stock)
            #print(lot_to_buy,allocated_amount,close_price_of_stock)
            if lot_to_buy>0:
                st.write(f'BUY {stock} for Rs.{allocated_amount}   :  {lot_to_buy} qty\n')
            else:
                 st.write(f'NO ENOUGH CAPITAL TO BUY THIS  {stock}\n')
    elif flag==2:
        for stock in stocks_extracted[:-1]:
            allocated_amount=initial_capital*(max_alloction/100)
            
            close_price_of_stock=daily_close_with_stock_index_percent.loc[stock,latest_rebal]
            lot_to_buy=round(allocated_amount/close_price_of_stock)
            #print(lot_to_buy,allocated_amount,close_price_of_stock)
            if lot_to_buy>0:
                st.write(f'BUY {stock} for Rs.{allocated_amount}   :  {lot_to_buy} qty\n')
            else:
                 st.write(f'NO ENOUGH CAPITAL TO BUY THIS  {stock}\n')
        balance=float(stocks_extracted[-1].split('_')[1])
        #print(balance)
        balance_cash=initial_capital*(balance/100)
        st.write(f'Hold Cash Of {balance_cash} in Initial Capital')
    return 
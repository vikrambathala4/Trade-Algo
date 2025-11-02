import pandas as pd
import numpy as np
from python_modules import calculations_class
def selection_function(final_df,select,top_n,look_forward_period):
    final_df=final_df.head(top_n)
    portfolio=[]
    final_selection_stock={}
    REBALS=final_df.columns.to_list()
    for ik in range(0,len(REBALS),look_forward_period):
        #print(REBALS[ik])
        lst8=final_df[REBALS[ik]].dropna().to_list()
        buffer=lst8
        #print(portfolio)
        #print(buffer)
        portfolio = calculations_class.Calculations_functions.rebalance(portfolio,buffer,select)
        #print(portfolio)
        final_selection_stock.update({REBALS[ik]:list(portfolio)})
    return calculations_class.Calculations_functions.dict_to_dataframe(final_selection_stock) 
        
    


import streamlit as st
import pandas as pd
from streamlit_modules import equity_plot
from python_modules import yearly_returns
def display_results(filtered_out_result,selection_out_result, mega_res_formatted, giga_1_formatted, cagr_summary,index_file):
    """
    Display selection output, performance summary, and formatted results.
    """
    st.subheader("📈 CAGR AND DRAWDOWN CALCULATION")

    summary = {
        "Metric": [
            "Max DD Period", "Max DD %", "Current Drawdown", "Current Drawdown Period",
            "Number of Drawdowns", "Median Drawdown", "Mean Drawdown", "CAGR", "Calmar", "Recent Down From High"
        ],
        "Value": cagr_summary
    }
    
    equity_curve = giga_1_formatted.loc['Daily Value'].values
    trading_days=giga_1_formatted.columns.to_list()
    
    res1=index_file[trading_days]
    temp_value=res1.loc[0,:]/res1.iloc[0,0]*100
    temp_value=pd.DataFrame(temp_value).T
    temp_value=temp_value.rename(index={0:'Cagr'})
    res1=pd.concat([res1,temp_value],axis=0)
    index_curve=res1.loc['Cagr'].values
    dates = pd.to_datetime(trading_days,format="%d-%m-%Y")
    
    fig = equity_plot.plot_equity_vs_index(equity_curve, index_curve, dates)

    df_summary = pd.DataFrame(summary)

    st.subheader("📊 Performance Summary")
    st.dataframe(df_summary)
    st.divider()
    st.subheader("Equity Curve vs Index Curve 1d-axis")
    st.pyplot(fig)
    st.divider()
    st.subheader("Equity Curve vs Index Curve 2d-axis")
    fig = equity_plot.double_axis_plot(dates, equity_curve, index_curve)
    st.pyplot(fig)
    st.divider()
    yearly_returns_list=yearly_returns.get_yearly_returns(filtered_out_result.copy(),giga_1_formatted.copy())

    st.subheader(" 🚀 YEAR-WISE RETURNS")
    for returns in yearly_returns_list:
        st.write(f"RETURNS ON {returns[0]} : {returns[1]}")
    st.divider()
    st.subheader("🔍 Filtered Stocks:")
    st.dataframe(filtered_out_result)
    st.divider()
    st.subheader("🥇 Selected Stocks:")
    st.dataframe(selection_out_result)
    st.divider()
    st.subheader('📈 Stocks Performance')
    st.dataframe(mega_res_formatted)
    st.divider()
    st.subheader('📈 Cagr Performance')
    st.dataframe(giga_1_formatted)

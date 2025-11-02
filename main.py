import pandas as pd
import yfinance as yf
import numpy as np
from collections import defaultdict
import matplotlib.pyplot as plt
from datetime import datetime, timedelta
from datetime import date as dates1
import time
import warnings
from itertools import zip_longest
import math
warnings.filterwarnings('ignore')
warnings.filterwarnings('error', category=DeprecationWarning)
import os
import streamlit as st
import importlib
from collections import OrderedDict


from python_modules import selecting_index,df_columns_to_ddmmyyyy,importing_dates,format_dates,fetching_rebals,extracting_stocks,data_from_yfinance,rebal_dict_creation,selection
from python_modules import formatting_daily_data,calculations_class,distance_period_calculation,multitrailer,Distance_Time_Period,creating_rebal_from_cagr_of_ps,creating_monthly_close,Rsi_filter2,fetching_index_file
from streamlit_modules import streamlit_result_display,pre_calculations,filters_calculations,equity_plot,stocks_buy_list
importlib.reload(equity_plot)

#CREATING INDEX FOR EACH INDEX STATE
if "selected_index_N500" not in st.session_state:
    st.session_state.selected_index_N500 = False

if "cached_index_data_N500" not in st.session_state:
    st.session_state.cached_index_data_N500 = None
    
if "selected_index_FUTURES" not in st.session_state:
    st.session_state.selected_index_FUTURES = False

if "cached_index_data_FUTURES" not in st.session_state:
    st.session_state.cached_index_data_FUTURES = None
    

if "selected_index_N100" not in st.session_state:
    st.session_state.selected_index_N100 = False

if "cached_index_data_N100" not in st.session_state:
    st.session_state.cached_index_data_N100 = None

    
if "selected_index_NN50" not in st.session_state:
    st.session_state.selected_index_NN50 = False
    
if "cached_index_data_NN50" not in st.session_state:
    st.session_state.cached_index_data_NN50 = None

if "selected_index_N50" not in st.session_state:
    st.session_state.selected_index_N50 = False

if "cached_index_data_N50" not in st.session_state:
    st.session_state.cached_index_data_N50 = None
    
    
st.title('EQUITY BACKTESTING')



# Single dropdown
index_input = st.selectbox(
    "AVAILABLE INDEX:",  # Label for dropdown
    ["N500","N100","NN50","N50","FUTURES"],
    key="index_selection"
)
# Initialize session_state values if not present
if "selected_index" not in st.session_state:
    st.session_state.selected_index = None
if "calc_result" not in st.session_state:
    st.session_state.calc_result = None
if "recalculate" not in st.session_state:
    st.session_state.recalculate = False
if "index_change_recalculate" not in st.session_state:
    st.session_state.index_change_recalculate = False

# Confirm button sets the flag and fruit
if st.button("✅ Confirm Selection"):
    session_key_index = f"selected_index_{st.session_state.index_selection}"
    
    session_key_cache = f"cached_index_data_{st.session_state.index_selection}"
    if st.session_state.selected_index != st.session_state.index_selection and  st.session_state[session_key_index]==False:
        st.session_state.selected_index = st.session_state.index_selection
        st.session_state.recalculate = True
        if st.session_state.recalculate and st.session_state.selected_index:
            # Call your separate calculation function
            st.subheader("Prerequisite Calculations") 
            #print(run_prerequisite_calculations(st.session_state.selected_index))
            major_pre_res=tuple(pre_calculations.run_prerequisite_calculations(st.session_state.selected_index))
            #print(major_pre_res)
            result,reb_c,dates_1M_c,rebal_start_dates_c,rebal_end_dates_c,daily_close_c,df52p_c,daily_close_monthly_c,daily_close_with_stock_index_percent_c,trail_10_c,trail_20_c,trail_60_c,trail_125_c,trail_250_c,trail_date_df_c,index_file,index_file_monthly,index_file_52=major_pre_res 
            # Store them in session_state
            st.session_state.result = result
            st.session_state.reb_c = reb_c
            st.session_state.dates_1M_c = dates_1M_c
            st.session_state.rebal_start_dates_c = rebal_start_dates_c
            st.session_state.rebal_end_dates_c = rebal_end_dates_c
            st.session_state.daily_close_c = daily_close_c
            st.session_state.df52p_c = df52p_c
            st.session_state.daily_close_monthly_c = daily_close_monthly_c
            st.session_state.daily_close_with_stock_index_percent_c = daily_close_with_stock_index_percent_c
            st.session_state.trail_10_c = trail_10_c
            st.session_state.trail_20_c = trail_20_c
            st.session_state.trail_60_c = trail_60_c
            st.session_state.trail_125_c = trail_125_c
            st.session_state.trail_250_c = trail_250_c
            st.session_state.trail_date_df_c = trail_date_df_c
            st.session_state.index_file_c=index_file
            st.session_state.index_file_monthly_c=index_file_monthly
            st.session_state.index_file_52_c=index_file_52
            # Store result in session state
            st.session_state.calc_result = result
            st.session_state.recalculate = False  # Reset flag
            st.session_state.index_change_recalculate=True
            if st.session_state.calc_result:
                st.success(st.session_state.calc_result)
            st.session_state[session_key_cache]=major_pre_res
            st.session_state[session_key_index]=True
            
    else:
        session_key_index = f"selected_index_{st.session_state.index_selection}"
        session_key_cache = f"cached_index_data_{st.session_state.index_selection}"
        if st.session_state[session_key_index] and st.session_state.selected_index!=st.session_state.index_selection:
            result,reb_c,dates_1M_c,rebal_start_dates_c,rebal_end_dates_c,daily_close_c,df52p_c,daily_close_monthly_c,daily_close_with_stock_index_percent_c,trail_10_c,trail_20_c,trail_60_c,trail_125_c,trail_250_c,trail_date_df_c,index_file,index_file_monthly,index_file_52=st.session_state[session_key_cache]
            # Store them in session_state
            st.session_state.result = result
            st.session_state.reb_c = reb_c
            st.session_state.dates_1M_c = dates_1M_c
            st.session_state.rebal_start_dates_c = rebal_start_dates_c
            st.session_state.rebal_end_dates_c = rebal_end_dates_c
            st.session_state.daily_close_c = daily_close_c
            st.session_state.df52p_c = df52p_c
            st.session_state.daily_close_monthly_c = daily_close_monthly_c
            st.session_state.daily_close_with_stock_index_percent_c = daily_close_with_stock_index_percent_c
            st.session_state.trail_10_c = trail_10_c
            st.session_state.trail_20_c = trail_20_c
            st.session_state.trail_60_c = trail_60_c
            st.session_state.trail_125_c = trail_125_c
            st.session_state.trail_250_c = trail_250_c
            st.session_state.trail_date_df_c = trail_date_df_c
            st.session_state.index_file_c=index_file
            st.session_state.index_file_monthly_c=index_file_monthly
            st.session_state.index_file_52_c=index_file_52
            st.session_state.selected_index=st.session_state.index_selection
            st.session_state.index_change_recalculate=True
            st.info(f"🔁 Index : {st.session_state.selected_index } — found  and index was assigned.")
        elif st.session_state.selected_index==st.session_state.index_selection:
            st.session_state.index_change_recalculate=True
            st.info(f"🔁 Already confirmed same index : {st.session_state.selected_index } — found  no need to recalculate ")
#-------------------------------------------------------------------------------------------------------------------------------------------------------
# filter choosing section

filter_options = [
    "RSI FILTER",
    "PLAIN FILTER",
    "52 WEEK DROP",
    "52 WEEK ALWAYS",
    "DISTANCE TIME PERIOD",
    "GROWTH VALUE",
    "GROWTH VALUE 3YEARS"
]

# GIVE DRAWDOWN ONLY AFTER PREREQUISTE CALCULATIONS DONE

# Initialize session state
if "confirmed_filters" not in st.session_state:
    st.session_state.confirmed_filters = []
if "recalculate_filters" not in st.session_state:
    st.session_state.recalculate_filters = False

if "filter_parameters" not in st.session_state:
    st.session_state.filter_parameters = OrderedDict()

num_filters=int()
ordered_dict_final={}
st.divider()
if st.session_state.calc_result:
    st.markdown(" ")
    st.markdown(" ")
    st.markdown("### 🔧 Choose Filters and Set Parameters")

    num_filters = st.number_input(
        "How many filters do you want to apply?",
        min_value=1, max_value=len(filter_options), value=3, step=1
    )

    temp_selected_filters = []
    temp_parameters = {}

    

    for i in range(num_filters):
        remaining_options = [f for f in filter_options if f not in temp_selected_filters]
        selected = st.selectbox(f"Filter {i+1}", remaining_options, key=f"filter_select_{i}")
        temp_selected_filters.append(selected)

        # Get parameter input for each filter
        with st.expander(f"⚙️ Input for '{selected}'"):
            param_block = {}
        
            if selected == "RSI FILTER":
                rsi_buy_threshold = st.slider("RSI BUY Threshold", 0, 100, 75, key=f"rsi_buy_threshold_{i}")
                rsi_sell_threshold = st.slider("RSI SELL Threshold", 0, 100, 65, key=f"rsi_sell_threshold_{i}")
                rsi_length = st.number_input("RSI Period", 1, 50, 7, key=f"rsi_length_{i}")
                param_block = {
                    "rsi_buy_threshold": rsi_buy_threshold,
                    "rsi_sell_threshold": rsi_sell_threshold,
                    "rsi_length": rsi_length
                }
            elif selected == "PLAIN FILTER":
                trail_10_weight_plain = st.number_input("Trail 10 Weight", 0.0, 1.0, 0.1, 0.1, format="%.2f", key=f"trail_10_weight_plain_{i}")
                trail_20_weight_plain = st.number_input("Trail 20 Weight", 0.0, 1.0, 0.4, 0.1, format="%.2f", key=f"trail_20_weight_plain_{i}")
                trail_60_weight_plain = st.number_input("Trail 60 Weight", 0.0, 1.0, 0.4, 0.1, format="%.2f", key=f"trail_60_weight_plain_{i}")
                trail_125_weight_plain = st.number_input("Trail 125 Weight", 0.0, 1.0, 0.1, 0.1, format="%.2f", key=f"trail_125_weight_plain_{i}")
                param_block = {
                    "trail_10_weight_plain": trail_10_weight_plain,
                    "trail_20_weight_plain": trail_20_weight_plain,
                    "trail_60_weight_plain": trail_60_weight_plain,
                    "trail_125_weight_plain": trail_125_weight_plain,
                    
                    
                }
            elif selected == "52 WEEK DROP":
                ath_pct_drop = st.number_input("Drop 52 Week High (%)", 0, 25, 10, 1, key=f"ath_pct_drop_{i}")
                trail_10_weight_drop = st.number_input("Trail 10 Weight", 0.0, 1.0, 0.1, 0.1, format="%.2f", key=f"trail_10_weight_drop_{i}")
                trail_20_weight_drop = st.number_input("Trail 20 Weight", 0.0, 1.0, 0.4, 0.1, format="%.2f", key=f"trail_20_weight_drop_{i}")
                trail_60_weight_drop = st.number_input("Trail 60 Weight", 0.0, 1.0, 0.4, 0.1, format="%.2f", key=f"trail_60_weight_drop_{i}")
                trail_125_weight_drop = st.number_input("Trail 125 Weight", 0.0, 1.0, 0.1, 0.1, format="%.2f", key=f"trail_125_weight_drop_{i}")
                param_block = {
                    "ath_pct_drop":ath_pct_drop,
                    "trail_10_weight_drop": trail_10_weight_drop,
                    "trail_20_weight_drop": trail_20_weight_drop,
                    "trail_60_weight_drop": trail_60_weight_drop,
                    "trail_125_weight_drop": trail_125_weight_drop,
                    
                    
                }
            elif selected == "52 WEEK ALWAYS":
                ath_pct_always = st.number_input("Drop 52 Week High (%)", 0, 25, 10, 1, key=f"ath_pct_always_{i}")
                trail_10_weight_always = st.number_input("Trail 10 Weight", 0.0, 1.0, 0.1, 0.1, format="%.2f", key=f"trail_10_weight_always_{i}")
                trail_20_weight_always = st.number_input("Trail 20 Weight", 0.0, 1.0, 0.4, 0.1, format="%.2f", key=f"trail_20_weight_always_{i}")
                trail_60_weight_always = st.number_input("Trail 60 Weight", 0.0, 1.0, 0.4, 0.1, format="%.2f", key=f"trail_60_weight_always_{i}")
                trail_125_weight_always = st.number_input("Trail 125 Weight", 0.0, 1.0, 0.1, 0.1, format="%.2f", key=f"trail_125_weight_always_{i}")
                param_block = {
                    "ath_pct_always":ath_pct_always,
                    "trail_10_weight_always": trail_10_weight_always,
                    "trail_20_weight_always": trail_20_weight_always,
                    "trail_60_weight_always": trail_60_weight_always,
                    "trail_125_weight_always": trail_125_weight_always,
                }
            elif selected == "GROWTH VALUE":
                five_year_profit = st.number_input("Five Year Profit %", 0.0, 100.0, 20.0, format="%.2f", key=f"five_year_profit_{i}")
                three_year_profit = st.number_input("Three Year Profit %", 0.0, 100.0, 20.0, format="%.2f", key=f"three_year_profit_{i}")
                five_year_sales = st.number_input("Five Year Sales %", 0.0, 100.0, 20.0, format="%.2f", key=f"five_year_sales_{i}")
                three_year_sales = st.number_input("Three Year Sales %", 0.0, 100.0, 20.0, format="%.2f", key=f"three_year_sales_{i}")
                param_block = {
                    "five_year_profit": five_year_profit,
                    "three_year_profit": three_year_profit,
                    "five_year_sales": five_year_sales,
                    "three_year_sales": three_year_sales
                }
            elif selected == "GROWTH VALUE 3YEARS":
            
                three_year_profit_3years = st.number_input("Three Year Profit %", 0.0, 100.0, 20.0, format="%.2f", key=f"three_year_profit__3years_{i}")
                
                three_year_sales_3years = st.number_input("Three Year Sales %", 0.0, 100.0, 20.0, format="%.2f", key=f"three_year_sales__3years_{i}")
                param_block = {
                    
                    "three_year_profit_3years": three_year_profit_3years,
                    
                    "three_year_sales_3years": three_year_sales_3years
                } 
            elif selected == "DISTANCE TIME PERIOD":
                ath_pct_dtp = st.number_input("Drop 52 Week High (%)", 0, 25, 10, 1, key=f"ath_pct_dtp_{i}")
                trail_10_weight_dtp = st.number_input("Trail 10 Weight", 0.0, 1.0, 0.1, 0.1, format="%.2f", key=f"trail_10_weight_dtp_{i}")
                trail_20_weight_dtp = st.number_input("Trail 20 Weight", 0.0, 1.0, 0.4, 0.1, format="%.2f", key=f"trail_20_weight_dtp_{i}")
                trail_60_weight_dtp = st.number_input("Trail 60 Weight", 0.0, 1.0, 0.4, 0.1, format="%.2f", key=f"trail_60_weight_dtp_{i}")
                trail_125_weight_dtp = st.number_input("Trail 125 Weight", 0.0, 1.0, 0.1, 0.1, format="%.2f", key=f"trail_125_weight_dtp_{i}")
                distance_value_min = st.number_input("Minimum Days Since Drop", 0, 200, 20, key=f"min_days_52w_{i}")
                distance_value_max = st.number_input("Maximum Days Since Drop", 0, 200, 60, key=f"max_days_52w_{i}")
                param_block = {
                    "ath_pct_dtp":ath_pct_dtp,
                    "trail_10_weight_dtp": trail_10_weight_dtp,
                    "trail_20_weight_dtp": trail_20_weight_dtp,
                    "trail_60_weight_dtp": trail_60_weight_dtp,
                    "trail_125_weight_dtp": trail_125_weight_dtp,
                    "distance_value_min": distance_value_min,
                    "distance_value_max": distance_value_max
                }
        
            # Save uniquely per filter and index
            temp_parameters[f"{selected}_{i}"] = param_block
        
            # Compare with session state for change detection
            if (
                f"{selected}_{i}" not in st.session_state.filter_parameters or
                st.session_state.filter_parameters[f"{selected}_{i}"] != param_block
            ):
                recalc_required = True

# Confirm Button
    if st.button("✅ Confirm Filters"):
        
        param_changed = False
    
        # Compare existing vs current input parameters
        for i, filt in enumerate(temp_selected_filters):
            key = f"{filt}_{i}"
            current_param = temp_parameters.get(key, {})
            existing_param = st.session_state.filter_parameters.get(key, {})
        
            if current_param != existing_param :
                param_changed = True
                break
        
        # Check if filter selection changed
        filters_changed = st.session_state.confirmed_filters != temp_selected_filters
        
        # If anything changed, update
        if filters_changed or param_changed or st.session_state.index_change_recalculate  :
            st.session_state.index_change_recalculate=False
            st.session_state.confirmed_filters = temp_selected_filters.copy()
            st.session_state.filter_parameters = temp_parameters.copy()
            st.session_state.recalculate_filters = True
            st.session_state.last_trail_input_dict=None
            
            st.success("✅ Filters and parameters confirmed. Recalculated")
        else:
            st.session_state.recalculate_filters = False
            st.info("✔️ Filters already confirmed — no change.")
        #ordered_dict_final.update({idx:filt})




# Copy filter info
final_filters = st.session_state.confirmed_filters.copy()
final_filters_params = st.session_state.filter_parameters.copy()

# Session state defaults
if "Analyze_completion" not in st.session_state:
    st.session_state.Analyze_completion = False
if "calculate_final_results" not in st.session_state:
    st.session_state.calculate_final_results = False
if "last_trail_input_dict" not in st.session_state:
    st.session_state.last_trail_input_dict = {}
if "allow_display_results" not in st.session_state:
    st.session_state.allow_display_results = False
if "mega_res" not in st.session_state:
    st.session_state.mega_res = None
if "analyze_ran" not in st.session_state:
    st.session_state.analyze_ran = False
if "initial_capital_input" not in st.session_state:
    st.session_state.initial_capital_input = 250000
if "show_allocation_result" not in st.session_state:
    st.session_state.show_allocation_result = False
if st.session_state.confirmed_filters:
    i = 0

    

    # --- Additional Parameters ---
    st.markdown(" ")
    st.markdown(" ")
    st.divider()
    st.subheader("🔧 Other Parameters")
    look_forward_period = st.number_input("Holding Period", 0, 25, 1, 1, key=f"look_forward_period_{i}")
    select = st.number_input("select", 0, 600, 10, 1, key=f"select_{i}")
    top_n = st.number_input("universe", 0, 600, 10, 1, key=f"top_n_{i}")
    max_allocation_per_stock = st.number_input("Max Allocation Per Stock (%)", 1, 100, 20, 1, key=f"max_allocation_per_stock_{i}")
    initial_capital = st.number_input("Initial Capital", value=st.session_state.initial_capital_input, key=f"initial_capital_input_{i}")
    
       # Initialize session state variables if not set
    if "exposure_filter_on" not in st.session_state:
        st.session_state.exposure_filter_on = False
    if "None_filter_on" not in st.session_state:
        st.session_state.None_filter_on = False
    if "index_52_filter_on" not in st.session_state:
        st.session_state.index_52_filter_on = False
    st.markdown(" ")
    st.markdown(" ")
    st.markdown("""
    <style>
    .streamlit-expanderHeader {
        font-size: 20px !important;
        font-weight: bold;
        color: #2c3e50;
    }
    </style>
    """, unsafe_allow_html=True)
    # Filter selection: Only one can be active
    custom_title = "📊 Exposure Control Filters"
    st.divider()
    with st.expander(custom_title, expanded=True):
        selected_filter = st.selectbox(
            "Available Filters:",
            options=["None", "Index Rsi Filter", "Index 52 Week Filter"]
        )


    # Set session state based on selection
    st.session_state.exposure_filter_on = selected_filter == "Index Rsi Filter"
    st.session_state.index_52_filter_on = selected_filter == "Index 52 Week Filter"
    st.session_state.None_filter_on = selected_filter == "None"
    
    # Add spacing and a section divider
    
   
    
    
    # Exposure Filter Parameters
    if st.session_state.exposure_filter_on:
        st.write("Index Rsi Filter Parameters")
        rsi_length_index = st.number_input("Rsi Length Index", value=7, key="rsi_length_index")
        rsi_thresold_index = st.number_input("Rsi Thresold Index", value=60, key="rsi_thresold_index")
        cutoff_percentage = st.number_input("Cash To Be Used (%)", value=50, key="cutoff_percentage")
        st.write(f"Exposure Filter with RSI Length: {rsi_length_index}, Threshold: {rsi_thresold_index}, Cutoff: {cutoff_percentage}")
   
    
    # Momentum Filter Parameters
    elif st.session_state.index_52_filter_on:
        st.write("Index 52 Week Filter Parameters")
        week_52_percent=st.number_input("Percentage Down", value=10, key="week_52_percent")
        cutoff_percentage_index = st.number_input("Cash To Be Used (%)", value=50, key="cutoff_percentage_index")
        st.write(f"Index 52 Week Filter with Percentage down: {week_52_percent}, Threshold: {cutoff_percentage_index}")
        
    else:
        st.info("Exposure control filters is OFF")

    if st.button("🔍 Analyze"):

        # 1. Capture trail weights and other parameters
        trail_input_dict = {
            "select": select,
            "universe": top_n,
            "holding_period": look_forward_period,
            "Max Allocation per Stock (%)": max_allocation_per_stock,
            "Initial Capital":initial_capital
        }
    
        
        st.session_state.select_c = select
        st.session_state.top_n_c = top_n
        st.session_state.look_forward_period_c = look_forward_period
        st.session_state.max_allocation_per_stock_c = max_allocation_per_stock
        if st.session_state.exposure_filter_on:
            trail_input_dict["Rsi Length Index"]=rsi_length_index
            trail_input_dict["Rsi Thresold Index"]=rsi_thresold_index
            trail_input_dict["Exposure Cutoff"]=cutoff_percentage
            #print({"Rsi Length":rsi_length_index,"Rsi Thresold":rsi_thresold_index,"Exposure Cutoff":cutoff_percentage})
        
        elif st.session_state.index_52_filter_on:
            trail_input_dict["Percentage Down"]=week_52_percent
            trail_input_dict["Exposure Cutoff"]=cutoff_percentage_index
        
        
       
            # Auto-confirm filters if not already confirmed
        if not st.session_state.confirmed_filters or st.session_state.recalculate_filters :
            st.session_state.confirmed_filters = temp_selected_filters.copy()
            st.session_state.filter_parameters = temp_parameters.copy()
            st.session_state.recalculate_filters = True
            st.session_state.last_trail_input_dict = None
            st.success("✅ Filters auto-confirmed from Analyze button")

            # Compare new vs old trail inputs
        if trail_input_dict != st.session_state.last_trail_input_dict or st.session_state.index_change_recalculate :
            st.session_state.last_trail_input_dict = trail_input_dict.copy()
            st.session_state.Analyze_completion = True
            st.session_state.allow_display_results = True
            st.session_state.index_change_recalculate=False
            show_cached = False
        else:
            st.info("⚠️ No change in parameters. Showing cached results.")
            st.session_state.Analyze_completion = True
            st.session_state.allow_display_results = False
            show_cached = True
    
        # Display parameter summary
        st.markdown("### 🧾 Parameters Used:")
        st.write(trail_input_dict)

        # Run calculations only if required
        if st.session_state.allow_display_results:
            st.success("✅ Running Analysis...")
            st.session_state.filtered_out_result = filters_calculations.calculate_final_results(
                st.session_state.reb_c,
                st.session_state.dates_1M_c,
                st.session_state.rebal_start_dates_c,
                st.session_state.rebal_end_dates_c,
                st.session_state.daily_close_c,
                st.session_state.df52p_c,
                st.session_state.daily_close_monthly_c,
                st.session_state.daily_close_with_stock_index_percent_c,
                st.session_state.trail_10_c,
                st.session_state.trail_20_c,
                st.session_state.trail_60_c,
                st.session_state.trail_125_c,
                st.session_state.trail_250_c,
                st.session_state.trail_date_df_c,
                st.session_state.confirmed_filters,
                st.session_state.filter_parameters,
                trail_input_dict
            )
            st.success("✅ Analysis completed")
        else:
            st.info("🟢 Using cached filtered results.")

        # Proceed to selection and plotting regardless
        
        st.session_state.selection_out_result = selection.selection_function(
            st.session_state.filtered_out_result,
            st.session_state.select_c,
            st.session_state.top_n_c,
            st.session_state.look_forward_period_c
        )
        
        st.divider()
        # Plot and display results
        if  st.session_state.None_filter_on==True:
            (mega_res_formatted,
             giga_1_formatted,
             text, a, b, c, d, e, f, g,
             cagr, calmer, current_down) = calculations_class.Calculations_functions.creating_plotter_result(
                st.session_state.selection_out_result,
                st.session_state.dates_1M_c,
                'rsi_vari',
                st.session_state.daily_close_with_stock_index_percent_c,
                st.session_state.select_c,
                st.session_state.max_allocation_per_stock_c
            )
            cagr_summary = [a, b, c, d, e, f, g, cagr, calmer, current_down]
            st.session_state.mega_res=mega_res_formatted
            st.session_state.show_allocation_result=True
            streamlit_result_display.display_results(
                st.session_state.filtered_out_result,
                st.session_state.selection_out_result,
                mega_res_formatted,
                giga_1_formatted,
                cagr_summary,
                st.session_state.index_file_c
            )

        elif st.session_state.exposure_filter_on==True:
            (mega_res_formatted,
             giga_1_formatted,
             text, a, b, c, d, e, f, g,
             cagr, calmer, current_down) = calculations_class.Calculations_functions.exposure_control_creating_plotter_result(
                st.session_state.selection_out_result,
                st.session_state.dates_1M_c,
                'rsi_vari',
                st.session_state.daily_close_with_stock_index_percent_c,
                st.session_state.select_c,
                st.session_state.max_allocation_per_stock_c,
                st.session_state.index_file_c,
                st.session_state.index_file_monthly_c,
                trail_input_dict.get("Rsi Length Index"),
                trail_input_dict.get("Rsi Thresold Index"),
                trail_input_dict.get("Exposure Cutoff")
            )
            cagr_summary = [a, b, c, d, e, f, g, cagr, calmer, current_down]
            st.session_state.mega_res=mega_res_formatted
            st.session_state.show_allocation_result=True
            streamlit_result_display.display_results(
                st.session_state.filtered_out_result,
                st.session_state.selection_out_result,
                mega_res_formatted,
                giga_1_formatted,
                cagr_summary,
                st.session_state.index_file_c
            )

        elif st.session_state.index_52_filter_on==True:
            print(st.session_state.index_file_52_c)
            (mega_res_formatted,
             giga_1_formatted,
             text, a, b, c, d, e, f, g,
             cagr, calmer, current_down) = calculations_class.Calculations_functions.exposure_control_52week_creating_plotter_result(
                st.session_state.selection_out_result,
                st.session_state.dates_1M_c,
                'rsi_vari',
                st.session_state.daily_close_with_stock_index_percent_c,
                st.session_state.select_c,
                st.session_state.max_allocation_per_stock_c,
                st.session_state.index_file_c,
                st.session_state.index_file_52_c,
                trail_input_dict.get("Percentage Down"),
                trail_input_dict.get("Exposure Cutoff")
            )
            cagr_summary = [a, b, c, d, e, f, g, cagr, calmer, current_down]
            st.session_state.mega_res=mega_res_formatted
            st.session_state.show_allocation_result=True
            streamlit_result_display.display_results(
                st.session_state.filtered_out_result,
                st.session_state.selection_out_result,
                mega_res_formatted,
                giga_1_formatted,
                cagr_summary,
                st.session_state.index_file_c
            )
# Portfolio Section inside Analyze
        st.divider()
        st.subheader("📦 Portfolio Allocation")
        
        
        # Show allocation only if confirmed
        if st.session_state.show_allocation_result:
            with st.expander("📊 Portfolio Allocation Result", expanded=False):
                try:
                    stocks_buy_list.calculate_allocation_initial_capital(
                        trail_input_dict.get("Initial Capital"),
                        st.session_state.selection_out_result,
                        st.session_state.mega_res,
                        st.session_state.daily_close_with_stock_index_percent_c
                    )
                except Exception as e:
                    st.error(f"❌ Error in allocation: {e}")

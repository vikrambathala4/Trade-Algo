
from python_modules import selecting_index,df_columns_to_ddmmyyyy,importing_dates,format_dates,fetching_rebals,extracting_stocks,data_from_yfinance,rebal_dict_creation,selection
from python_modules import formatting_daily_data,calculations_class,distance_period_calculation,multitrailer,Distance_Time_Period,creating_rebal_from_cagr_of_ps,creating_monthly_close,Rsi_filter2
def calculate_final_results(reb,dates_1M,rebal_start_dates,rebal_end_dates,daily_close,
                            df52p,daily_close_monthly,daily_close_with_stock_index_percent,
                            trail_10,trail_20,trail_60,trail_125,trail_250,trail_date_df,final_filters,final_filters_params,trail_input_dict):
    print(final_filters,final_filters_params,trail_input_dict)
    temp_df=reb.copy()
    for ik in range(0,len(final_filters)):
        current_filter=final_filters[ik]
        temp_dict={}
        if current_filter=="RSI FILTER":
            temp_dict=final_filters_params.get(f'RSI FILTER_{ik}')
            rsi_length=temp_dict.get('rsi_length')
            rsi_buy_threshold=temp_dict.get('rsi_buy_threshold')
            rsi_sell_threshold=temp_dict.get('rsi_sell_threshold')
            temp_df=Rsi_filter2.Rsi_filter.rsi_filter(temp_df,daily_close,daily_close_monthly,
                                          dates_1M,rebal_start_dates,rebal_end_dates,rsi_length,rsi_buy_threshold,rsi_sell_threshold)
        if current_filter=="PLAIN FILTER":
            temp_dict=final_filters_params.get(f'PLAIN FILTER_{ik}')
            trail_10_weight=temp_dict.get('trail_10_weight_plain')
            trail_20_weight=temp_dict.get('trail_20_weight_plain')
            trail_60_weight=temp_dict.get('trail_60_weight_plain')
            trail_125_weight=temp_dict.get('trail_125_weight_plain')
            
            temp_df=multitrailer.Variations.variation_plain(temp_df,rebal_start_dates,rebal_end_dates,daily_close_with_stock_index_percent,trail_10,trail_20,
                         trail_60,trail_125,dates_1M,trail_10_weight,trail_20_weight,trail_60_weight,trail_125_weight)
        if current_filter=="52 WEEK DROP":
            temp_dict=final_filters_params.get(f'52 WEEK DROP_{ik}')
            trail_10_weight=temp_dict.get('trail_10_weight_drop')
            trail_20_weight=temp_dict.get('trail_20_weight_drop')
            trail_60_weight=temp_dict.get('trail_60_weight_drop')
            trail_125_weight=temp_dict.get('trail_125_weight_drop')
            ath_pct=temp_dict.get('ath_pct_drop')
            top_n=trail_input_dict.get('universe')
            temp_df=multitrailer.Variations.variation_52week_drop(temp_df,df52p,rebal_start_dates
                                                                ,rebal_end_dates,top_n,daily_close_with_stock_index_percent,
                                                                  trail_10,trail_20,trail_60,trail_125,
                                                                  dates_1M,trail_10_weight,trail_20_weight,trail_60_weight,trail_125_weight,ath_pct)
        if current_filter=="52 WEEK ALWAYS":
            temp_dict=final_filters_params.get(f'52 WEEK ALWAYS_{ik}')
            trail_10_weight=temp_dict.get('trail_10_weight_always')
            trail_20_weight=temp_dict.get('trail_20_weight_always')
            trail_60_weight=temp_dict.get('trail_60_weight_always')
            trail_125_weight=temp_dict.get('trail_125_weight_always')
            ath_pct=temp_dict.get('ath_pct_always')
            temp_df=multitrailer.Variations.variation_52week_always(temp_df,df52p,
                                                                    rebal_start_dates,rebal_end_dates,daily_close_with_stock_index_percent,trail_10,trail_20,
                        trail_60,trail_125,dates_1M,trail_10_weight,trail_20_weight,trail_60_weight,trail_125_weight,ath_pct)
        if current_filter=="DISTANCE TIME PERIOD":
            temp_dict=final_filters_params.get(f'DISTANCE TIME PERIOD_{ik}')
            trail_10_weight=temp_dict.get('trail_10_weight_dtp')
            trail_20_weight=temp_dict.get('trail_20_weight_dtp')
            trail_60_weight=temp_dict.get('trail_60_weight_dtp')
            trail_125_weight=temp_dict.get('trail_125_weight_dtp')
            ath_pct=temp_dict.get('ath_pct_dtp')
            
            distance_value_min=temp_dict.get('distance_value_min')
            distance_value_max=temp_dict.get('distance_value_max')
            temp_df=Distance_Time_Period.variation_distance_time_period(temp_df,df52p,trail_date_df,rebal_start_dates,rebal_end_dates,
                                daily_close_with_stock_index_percent,
                             trail_10,trail_20,trail_60,trail_125,dates_1M,trail_10_weight,trail_20_weight,
                                   trail_60_weight,trail_125_weight,ath_pct,distance_value_min,distance_value_max)
        if current_filter=="GROWTH VALUE":
            temp_dict=final_filters_params.get(f'GROWTH VALUE_{ik}')
            five_year_profit=temp_dict.get('five_year_profit')
            three_year_profit=temp_dict.get('three_year_profit')
            five_year_sales=temp_dict.get('five_year_sales')
            three_year_sales=temp_dict.get('three_year_sales')
            temp_df=creating_rebal_from_cagr_of_ps.create_rebal(temp_df,dates_1M,five_year_profit,three_year_profit,five_year_sales,three_year_sales)
        
        if current_filter=="GROWTH VALUE 3YEARS":
            temp_dict=final_filters_params.get(f'GROWTH VALUE 3YEARS_{ik}')
            
            three_year_profit_3years=temp_dict.get('three_year_profit_3years')
            
            three_year_sales_3years=temp_dict.get('three_year_sales_3years')
            temp_df=creating_rebal_from_cagr_of_ps.create_rebal_only_3years(temp_df,dates_1M,three_year_profit_3years,three_year_sales_3years)
        
            
    return temp_df
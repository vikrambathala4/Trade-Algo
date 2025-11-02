# index_selector.py
import streamlit as st
from streamlit_modules import pre_calculations

def run_index_selection():
    st.subheader("SELECT INDEX")
    index_input = st.selectbox("AVAILABLE INDEX:", ["N500",,"N100","NN50","N50", "FUTURES"], key="index_selection")

    if "selected_index" not in st.session_state:
        st.session_state.selected_index = None
    if "calc_result" not in st.session_state:
        st.session_state.calc_result = None
    if "recalculate" not in st.session_state:
        st.session_state.recalculate = False

    if st.session_state.selected_index != st.session_state.index_selection:
        st.session_state.selected_index = st.session_state.index_selection
        st.session_state.recalculate = True
        if st.session_state.recalculate and st.session_state.selected_index:
            st.subheader("Prerequisite Calculations")
            result, *others = pre_calculations.run_prerequisite_calculations(st.session_state.selected_index)
            keys = ["result", "reb_c", "dates_1M_c", "rebal_start_dates_c", "rebal_end_dates_c",
                    "daily_close_c", "df52p_c", "daily_close_monthly_c", "daily_close_with_stock_index_percent_c",
                    "trail_10_c", "trail_20_c", "trail_60_c", "trail_125_c", "trail_date_df_c"]

            for k, v in zip(keys, [result, *others]):
                st.session_state[k] = v

            st.session_state.calc_result = result
            st.session_state.recalculate = False
            if result:
                st.success(result)

    if st.session_state.calc_result:
        return {k: st.session_state[k] for k in keys}
    else:
        return None
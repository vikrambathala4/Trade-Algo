def rebal_dicts(REBALS,dates_1M):
    rebal_start_dates = {}
    rebal_end_dates = {}
    for rebal in REBALS:
            if rebal==REBALS[-1]:
                rebal_start_dates[rebal] = dates_1M[dates_1M.index(rebal)]
                rebal_end_dates[rebal] = dates_1M[dates_1M.index(rebal)]
            else:
                rebal_start_dates[rebal] = dates_1M[dates_1M.index(rebal)]
                rebal_end_dates[rebal] = dates_1M[dates_1M.index(rebal)+1]
    return rebal_start_dates,rebal_end_dates


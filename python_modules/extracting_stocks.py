from python_modules import fetching_rebals
def create_stock_list(reb,INDEX):
    REBALS=fetching_rebals.fetch_rebal_from_df(reb)
    tickers=[]
    for rebal in REBALS:
        # print(rebal)
        df_getting_stocks = reb.astype(str).copy()
        #print(df_getting_stocks)
        tickers.extend((df_getting_stocks[rebal].dropna()).to_list())
    stocks=list(set(tickers))
    # print(len(stocks))
    stocks = [x + '.NS' for x in stocks]

    if INDEX=='n500':
        stocks.append('^CRSLDX')
    elif INDEX=='n100':
        stocks.append('^CNX100')
    elif INDEX=='fando':
        stocks.append('^CRSLDX')
    elif INDEX=='nn50':
        stocks.append('^NSMIDCP')
    elif INDEX=='n50':
        stocks.append('^NSEI')
    stocks.sort()
    return stocks
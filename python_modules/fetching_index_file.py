import pandas as pd

def fetch_file(inp):
    if inp =='n500':
        reb=pd.read_csv(f'index_files/{inp}_index.csv',index_col=0)
        reb=reb.reset_index().rename(columns={'time':'Date','close':'Close'})
        reb=reb[['Date','Close']]
        reb=pd.DataFrame(reb.set_index('Date').T.rename(index={'Close':100}))
        return reb
    if inp =='fando':
        inp='n100' #hardcoded because futures has nocmparsion index
        reb=pd.read_csv(f'index_files/{inp}_index.csv',index_col=0)
        reb=reb.reset_index().rename(columns={'time':'Date','close':'Close'})
        reb=reb[['Date','Close']]
        reb=pd.DataFrame(reb.set_index('Date').T.rename(index={'Close':100}))
        return reb

    if inp =='n50':
        reb=pd.read_csv(f'index_files/{inp}_index.csv',index_col=0)
        reb=reb.reset_index().rename(columns={'time':'Date','close':'Close'})
        reb=reb[['Date','Close']]
        reb=pd.DataFrame(reb.set_index('Date').T.rename(index={'Close':100}))
        return reb

    if inp =='nn50':
        reb=pd.read_csv(f'index_files/{inp}_index.csv',index_col=0)
        reb=reb.reset_index().rename(columns={'time':'Date','close':'Close'})
        reb=reb[['Date','Close']]
        reb=pd.DataFrame(reb.set_index('Date').T.rename(index={'Close':100}))
        return reb

    if inp =='n100':
        reb=pd.read_csv(f'index_files/{inp}_index.csv',index_col=0)
        reb=reb.reset_index().rename(columns={'time':'Date','close':'Close'})
        reb=reb[['Date','Close']]
        reb=pd.DataFrame(reb.set_index('Date').T.rename(index={'Close':100}))
        return reb
    else:
        return 0
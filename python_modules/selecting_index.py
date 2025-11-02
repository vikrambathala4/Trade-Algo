import pandas as pd
def choosing_index(inp):
    if inp =='n500':
        reb=pd.read_csv(f'rebal_files/{inp}.csv',index_col=0)
        reb = reb.iloc[:,::-1]
        reb = reb.iloc[:,:]
        return reb
    if inp =='fando':
        reb=pd.read_csv(f'rebal_files/{inp}.csv',index_col=0)
        reb = reb.iloc[:,:]
        return reb

    if inp =='n50':
        reb=pd.read_csv(f'rebal_files/{inp}.csv',index_col=0)
        reb = reb.iloc[:,:]
        return reb

    if inp =='nn50':
        reb=pd.read_csv(f'rebal_files/{inp}.csv',index_col=0)
        reb = reb.iloc[:,:]
        return reb

    if inp =='n100':
        reb=pd.read_csv(f'rebal_files/{inp}.csv',index_col=0)
        reb = reb.iloc[:,:]
        return reb
    else:
        return 0
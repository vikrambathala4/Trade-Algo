import pandas as pd
# Function to count trailing zeros from the right
def count_trailing_zeros(row,stock_name):
    nearest_zero = {}
    # Assuming 's' is your Series: index = date, value = number
    #row =row.sort_index(ascending=False)  # Make sure we're going from latest to earliest
    
    # Initialize output dict
    nearest_future_zero = {}
    next_zero_date = None
    
    # Iterate from latest to oldest
    for date, value in row.items():
        
        if value == 0.0:
            next_zero_date = date  # update latest known zero
        nearest_future_zero[date] = next_zero_date
    nearest_future_zero_int={}
    for z in nearest_future_zero.items():
        #print(type(z))
        start=z[1]
        if z[1]!=None:
            #print(z)
            end=z[0]
            #print(len(row.loc[start:end].to_list())-1)
            nearest_future_zero_int[z[0]]=int(len(row.loc[start:end].to_list())-1)
        else:
            nearest_future_zero_int[z[0]]=None
            #print('none')
        #break
    # Convert to DataFrame for viewing
    result_df = pd.DataFrame({
        stock_name: pd.Series(nearest_future_zero_int)
    })  # Sort back by date ascending if needed
    
    #print(nearest_future_zero)
    #print(nearest_future_zero_int)
    return(result_df)
def main(dft):
    trail_date_df=pd.DataFrame()
    stocks_list=dft.index.to_list()
    for l in stocks_list:
        r=(count_trailing_zeros(dft.loc[l,:],l))
        
        trail_date_df=pd.concat([trail_date_df,r],axis=1)
    return trail_date_df.T
    
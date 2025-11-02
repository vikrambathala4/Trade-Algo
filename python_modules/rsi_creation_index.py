import pandas as pd 
import numpy as np


class Rsi_creation:
    def calculate_rsi_rma_exact(series, length=14):
        
        change = series.diff()
    
        
        gain = change.where(change > 0, 0.0)
        loss = -change.where(change < 0, 0.0)
    
        rsi = pd.Series(index=series.index, dtype=float)
    
        # Find the first valid price index (when stock starts trading)
        first_valid = series.first_valid_index()
        if first_valid is None:
            return rsi  # Entire series is NaN, return NaN RSI
    
        first_valid_pos = series.index.get_loc(first_valid)
        start = first_valid_pos + length
    
        if len(series) <= start:
            # Not enough data to calculate RSI
            return rsi
    
        # Calculate initial average gain/loss over first 'length' periods after stock listing
        avg_gain = gain.iloc[first_valid_pos:start].mean()
        avg_loss = loss.iloc[first_valid_pos:start].mean()
    
        # RSI undefined before stock listing + enough data, so keep NaN there
        for i in range(start, len(series)):
            avg_gain = (avg_gain * (length - 1) + gain.iat[i]) / length
            avg_loss = (avg_loss * (length - 1) + loss.iat[i]) / length
    
            if avg_loss == 0:
                rsi.iat[i] = 100
            else:
                rs = avg_gain / avg_loss
                rsi.iat[i] = 100 - (100 / (1 + rs))

        return rsi
    def rsi_dataframe_creation(df7,rsi_length):
        #return daily_close_monthly
        df7=df7.copy()
        df8=df7.set_index('Stock')
        rsi = df8.apply(lambda x: Rsi_creation.calculate_rsi_rma_exact(x,rsi_length), axis=1)
        rsi.fillna(-99,inplace=True)
        return rsi
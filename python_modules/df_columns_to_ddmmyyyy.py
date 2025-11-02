from datetime import datetime
import pandas as pd
def convert_colname_to_ddmmyyyy(col):
    try:
        # Try parsing as a date
        date_obj = datetime.strptime(col, "%d/%m/%Y")
        return date_obj.strftime("%d-%m-%Y")
    except:
        # If not a date, return the column as is (e.g., first column might be "Symbol", etc.)
        return col

def convert_df_to_ddmmyyyy(df13):
    df13.columns = [convert_colname_to_ddmmyyyy(col) for col in df13.columns]
    return df13
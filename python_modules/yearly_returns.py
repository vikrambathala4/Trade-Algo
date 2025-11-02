from datetime import datetime
from collections import defaultdict

# Convert to datetime


# Function to get Jan start and Dec end with fallback
def get_start_end(dates_list):
    months = sorted(dates_list, key=lambda x: x.month)
    
    # Start date logic
    jan_dates = [d for d in months if d.month == 1]
    start_date = jan_dates[0] if jan_dates else months[0]
    
    # End date logic
    dec_dates = [d for d in months if d.month == 12]
    end_date = dec_dates[-1] if dec_dates else months[-1]
    
    return start_date.strftime("%d-%m-%Y"), end_date.strftime("%d-%m-%Y")

def get_yearly_returns(res,giga_1_formatted):
    REBALS=res.columns.to_list()
    date_objects = [datetime.strptime(d, "%d-%m-%Y") for d in REBALS]
    
    # Group by year
    year_map = defaultdict(list)
    for dt in date_objects:
        year_map[dt.year].append(dt)
    export_list=[]
    for year in sorted(year_map.keys()):
        
        start, end = get_start_end(year_map[year])
        #print(f"{year}: Start = {start}, End = {end}")
        if start!=REBALS[0]:
            start_value=giga_1_formatted.loc['Daily Value',start]
            end_value=giga_1_formatted.loc['Daily Value',end]
            #print(start_value,end_value)
            #print(f'Returns in {year} : {((end_value-start_value)/start_value)*100}\n')
            export_list.append([year,((end_value-start_value)/start_value)*100])
        else:
            start_value=100
            
            end_value=giga_1_formatted.loc['Daily Value',end]
            #print(start_value,end_value)
            #print(f'Returns in {year} : {((end_value-start_value)/start_value)*100}\n')
            export_list.append([year,((end_value-start_value)/start_value)*100])
    return export_list
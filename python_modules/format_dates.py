from datetime import datetime
def format_list_datetime(date_lst):
    out_lst=[]
    try:
        for date_str in date_lst:
            dt = datetime.strptime(date_str, '%d/%m/%Y')
            out_lst=out_lst+[dt.strftime('%d-%m-%Y')]
        return out_lst
    except ValueError: 
        return date_lst
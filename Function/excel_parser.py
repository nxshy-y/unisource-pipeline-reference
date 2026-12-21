from openpyxl import load_workbook
import psycopg2


#TODO: Convert excel file to Dict and Tuple
#TODO: Implement Batch Execution to upload values


def parser(path):
    """
    Function will handle the conversion to dict and query executions
    """
    try:
        clean_wb = load_workbook(path, data_only=True)
    except FileNotFoundError as e:
        return "File cannot be found or read from",e
    

    clean_ws = clean_wb.active
    #remapped tuple rows into dict
    dict_list = [dict(zip((cell.value for cell in clean_ws[1]), data_row)) for data_row in clean_ws.iter_rows(min_row=2,values_only=True)]
    return dict_list
    
def load(dict_list):
    #TODO: Set up upsert statement and successful batch execution
    #TODO: Handle rollbacks and commits
    pass
        
def main():
    FILE_PATH="../Data/Cleaned_Data.xlsx"
    load(parser(FILE_PATH))

main()
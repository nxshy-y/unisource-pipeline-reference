from openpyxl import load_workbook
from psycopg2.extras import execute_values
from Connection.connection import Connect as c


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
    
def load(dict_list, curr):
    #TODO: Set up upsert statement and successful batch execution
    #TODO: Handle rollbacks and commits
    
    #mySQL handles type conversion but use %s mainly 
    # UPDATE is which table to modify, SET is which columns to modify
    query_faculty = "INSERT INTO Faculty (faculty_number,faculty_first_name,faculty_last_name,date_of_birth) VALUES (%s,%s,%s,%s) ON CONFLICT (faculty_key) DO UPDATE (faculty_first_name,faculty_last_name,date_of_birth)"
    query_course = " INSERT INTO Course (course_registration_number,course_name,course_subject_code,course_number,course_sections,season) VALUES (%s,%s,%s,%s,%s,%s) ON CONFLICT (course_registration_number) DO UPDATE (course_name,course_number,course_sections,season)"

    values_faculty = tuple(
    dict_list[key] for key in (
        "faculty_number",
        "faculty_first_name",
        "faculty_last_name",
        "date_of_birth"
    )
    
    )
    values_course = tuple(
    dict_list[key] for key in (
        "course_registration_number",
        "course_name",
        "course_subject_code",
        "course_number",
        "course_sections",
        "season"
    )
    )
    
    try:
        execute_values(curr,query_faculty,values_faculty)
    except Exception:
        pass
    
    try:
        execute_values(curr,query_course,values_course)
    except Exception:
        pass
    
        
def main():
    
    try:
        conn = c.get_connection()
        curr = conn.cursor()
    except KeyError:
        pass 
    
    
    FILE_PATH="../Data/Cleaned_Data.xlsx"
    load(parser(FILE_PATH), curr)
    
    conn.comit()
    curr.close()
    conn.close()

main()
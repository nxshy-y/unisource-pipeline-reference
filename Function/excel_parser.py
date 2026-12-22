from openpyxl import load_workbook
from psycopg2.extras import execute_values
from psycopg2.errors import (QueryCanceled)
from Connection.connection import Connect as c


#TODO: Convert excel file to Dict and Tuple
#TODO: Implement Batch Execution to upload values


def parser(path):
    """
    Function will handle the conversion to dict and query executions
    """

    clean_wb = load_workbook(path, data_only=True)

    

    clean_ws = clean_wb.active
    #remapped tuple rows into dict
    dict_list = [dict(zip((cell.value for cell in clean_ws[1]), data_row)) for data_row in clean_ws.iter_rows(min_row=2,values_only=True)]
    return dict_list
    
def load(response, curr):
    
    #mySQL handles type conversion but use %s mainly 
    # UPDATE is which table to modify, SET is which columns to modify
    query_faculty = """
    INSERT INTO Faculty (
        faculty_number,
        faculty_first_name,
        faculty_last_name,
        date_of_birth
    )
    VALUES %s
    ON CONFLICT (faculty_key)
    DO UPDATE SET
        faculty_first_name = EXCLUDED.faculty_first_name,
        faculty_last_name = EXCLUDED.faculty_last_name,
        date_of_birth = EXCLUDED.date_of_birth
    """

    query_course = """
    INSERT INTO Course (
        course_registration_number,
        course_name,
        course_subject_code,
        course_number,
        course_sections,
        season
    )
    VALUES %s
    ON CONFLICT (course_registration_number)
    DO UPDATE SET
        course_name = EXCLUDED.course_name,
        course_number = EXCLUDED.course_number,
        course_sections = EXCLUDED.course_sections,
        season = EXCLUDED.season
    """


    faculty_keys = (
        "faculty_number",
        "faculty_first_name",
        "faculty_last_name",
        "date_of_birth"
    )

    course_keys = (
        "course_registration_number",
        "course_name",
        "course_subject_code",
        "course_number",
        "course_sections",
        "season"
    )

    values_faculty = [
        tuple(record[key] for key in faculty_keys)
        for record in response
    ]

    values_course = [
        tuple(record[key] for key in course_keys)
        for record in response
    ]
        
    try:
        curr.execute("SAVEPOINT faculty_savepoint")
        execute_values(curr, query_faculty, values_faculty)    
    except QueryCanceled:
        curr.execute("ROLLBACK TO SAVEPOINT faculty_savepoint") 
    else: 
        curr.execute("RELEASE SAVEPOINT faculty_savepoint")
        
    try:
        curr.execute("SAVEPOINT course_savepoint")
        execute_values(curr, query_course, values_course)    
    except QueryCanceled:
        curr.execute("ROLLBACK TO SAVEPOINT course_savepoint") 
    else: 
        curr.execute("RELEASE SAVEPOINT course_savepoint")
    
        
def main():
    

    conn = c.get_connection()
    curr = conn.cursor()

    
    
    FILE_PATH="../Data/Cleaned_Data.xlsx"
    load(parser(FILE_PATH), curr)
    
    conn.commit()
    curr.close()
    conn.close()

main()
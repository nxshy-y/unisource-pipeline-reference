from pathlib import Path 
import openpyxl
import re 
import os 




course_cols = ["course_sections","course_registration","course_subject_code","course_number","course_name","season"]
faculty_cols = ["faculty_number", "faculty_first_name", "favulty_last_name","date_of_birth"] 
section_cols = ["section_number"]

def process_excel(): 
    #set current working directory 
    os.chdir(os.path.dirname(os.path.realpath(__file__)))

    wb = openpyxl.load_workbook('Mock-Data-2.xlsx')
    ws = wb['Course_Sections_Raw']

    ws.delete_rows(3)
    
    remove_rows = []
    
    for row in ws.iter_rows(min_row=1, values_only=True): 
        for value in row: 
            
            #empty/ Nan/ None values 
            if value == " "| "TBD": 
                remove_rows.append(row)
            
            
        
    
    
    



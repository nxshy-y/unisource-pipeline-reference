from Function.excel_parser import parser, load
from Connection.connection import Connect as c
from Function.validation import Syllabus as s

def main():
    
    connection = c()
    conn = connection.get_connection()
    curr = conn.cursor()
  
    FILE_PATH="Data/Cleaned_Data.xlsx"
    load(parser(FILE_PATH), curr)
    syllabus = s()
    files, DRIVE = syllabus.drive_connection()
    syllabus.validation(files, DRIVE,curr)
    
    
    conn.commit()
    curr.close()
    conn.close()
 
    
    
    
    
    
    
if __name__ == "__main__":
    main()






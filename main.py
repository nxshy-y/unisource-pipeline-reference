from Connection.connection import Connect 
from Function.validation import Syllabus



def main():
    db = Connect() 
    #connecting to the database
    conn = db.get_connection()
    
    #connection to the drive 
    ptr = Syllabus() 
    unisource_drive = ptr.drive_connection()
    
    
    
    
    
    
if __name__ == "__main__":
    main()






import re 
from google.oauth2 import service_account
from google.oauth2.credentials import Credentials 
from googleapiclient.discovery import build
import os 
from dotenv import load_dotenv

class Syllabus: 
    
    def __init__(self): 
        pass 
    
    def drive_connection(self): 
        SCOPES = ["https://www.googleapis.com/auth/drive"]
        KEY_PATH = "./service-account.json"
        #service account is accessing the files
        creds = service_account.Credentials.from_service_account_file(KEY_PATH, scopes=SCOPES)
        DRIVE = build("drive", "v3", credentials=creds)
        
        #returns the unisource folder 
        UPLOAD_FOLDER = os.getenv("UPLOAD_FOLDER_ID")
        files = (
            DRIVE.files()
            .list(
                q=f"'{UPLOAD_FOLDER}' in parents and trashed = false",
                fields="files(name,createdTime,modifiedTime)"
            )
            .execute()
            .get('files', [])
        )
        
        return files 
    
    def validation(self,files,curr): 
        

        # 1. Compile filename regex
        filename_pattern = re.compile(
            r"\A"
            r"(?P<Dept>[A-Za-z]{3,5})[-_]?"
            r"(?P<Course>\d{3,5})[-_]"
            r"(?P<term>FA|SPR|SU|WIN)"
            r"(?P<year>\d{2})[-_]"
            r"(?P<First_name>[A-Za-z]+)"
            r"([-_](?P<Last_name>[A-Za-z]+))?"
            r"\.(?P<text>pdf)"
            r"\Z"
        )

        faulty_records = []
        success_records = []

        # 2. Process each file
        for file in files:

            file_name = file["name"]

            # 3. Validate filename
            match = filename_pattern.fullmatch(file_name)

            if match is None:
                faulty_records.append(
                    (file_name, "File name does not follow standard naming convention.")
                )
                continue

            # 4. Extract filename information
            Dept = match.group("Dept")
            Course = match.group("Course")

            # 5. Validate course against database
            curr.execute(
                """
                SELECT 1
                FROM Course
                WHERE course_number = %s
                AND course_subject_code = %s
                """,
                (Course, Dept)
            )

            if curr.fetchone() is None:
                faulty_records.append(
                    (file_name, "The Department or Course Number does not exist.")
                )
                continue
            else: 
                curr.execute(
                    """
                    INSERT INTO Syllabus (
                        syllabus_title,
                        syllabus_link,
                        syllabus_year,
                        created_at
                    )
                    VALUES (%s, %s, %s, %s)
                    ON CONFLICT (syllabus_title)
                    DO UPDATE SET
                        syllabus_link = EXCLUDED.syllabus_link,
                        syllabus_year = EXCLUDED.syllabus_year,
                        created_at = EXCLUDED.created_at
                    """,
                    (file_name, syllabus_link, syllabus_year, created_at)
                )
                success_records.append(file_name)

        # 6. Insert or update syllabus
        # Your INSERT / ON CONFLICT logic goes here

        return faulty_records,success_records

        
        
    def report(failed_records,success_records):
        #list for success for files that pass
        #List files that fail
        #Move them into designated folder
        pass
        
        
        
        
        







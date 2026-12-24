import re 
import os 
from datetime import datetime
from google.auth.transport.requests import Request
from google.oauth2.credentials import Credentials
from google_auth_oauthlib.flow import InstalledAppFlow
from googleapiclient.discovery import build
from googleapiclient.errors import HttpError
from googleapiclient.http import MediaIoBaseUpload
from io import BytesIO

class Syllabus: 
    
    def __init__(self): 
        pass 
    
    def drive_connection(self): 
        SCOPES = ["https://www.googleapis.com/auth/drive"]
        
        #creating credentials to acess and interact with drive
        creds = None
        DRIVE = None
        if os.path.exists("token.json"):
            creds = Credentials.from_authorized_user_file("token.json", SCOPES)
            DRIVE = build("drive", "v3", credentials=creds) 
        if not creds or not creds.valid:
            if creds and creds.expired and creds.refresh_token:
                creds.refresh(Request())
            else:
                flow = InstalledAppFlow.from_client_secrets_file(
                    "credentials.json", SCOPES
                )
                creds = flow.run_local_server(port=0)
            # Save the credentials for the next run
        with open("token.json", "w") as token:
            token.write(creds.to_json())

        
        #returns the unisource folder 
        UPLOAD_FOLDER = os.getenv("UPLOAD_FOLDER_ID")
        files = (
            DRIVE.files()
            .list(
                q=f"'{UPLOAD_FOLDER}' in parents and trashed = false",
                fields="files(id,name,createdTime,modifiedTime,webViewLink)"
            )
            .execute()
            .get('files', [])
        )
        
        return files, DRIVE 
    
    def validation(self,files,service,curr): 
        

        
        filename_pattern = re.compile(
            r"\A"
            r"(?P<Dept>[A-Za-z]{3,5})[-_]?"
            r"(?P<Course>\d{3,5})[-_]"
            r"(?P<Term>FA|SPR|SU|WIN)"
            r"(?P<Year>\d{2})[-_]"
            r"(?P<First_name>[A-Za-z]+)"
            r"([-_](?P<Last_name>[A-Za-z]+))?"
            r"\.(?P<text>pdf)"
            r"\Z"
        )
        
<<<<<<< HEAD
        
=======
        foldername_pattern = re.compile(

        )

>>>>>>> a2169b0a177ac98deec8b5e93a6c828a527bced8
        faulty_records = []
        success_records = []

        
        for file in files:

            file_name = file["name"]

            
            match = filename_pattern.fullmatch(file_name)

            if match is None:
                faulty_records.append(
                    (file_name, "File name does not follow standard naming convention.")
                )
                continue

            
            Dept = match.group("Dept")
            year = match.group("Year")
            Course = match.group("Course")
            Semester = match.group("Term")
<<<<<<< HEAD
=======
            Year = match.group("Year")

>>>>>>> a2169b0a177ac98deec8b5e93a6c828a527bced8
            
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
                        created_at,
                        updated_at
                    )
                    VALUES (%s, %s, %s, %s)
                    ON CONFLICT (syllabus_title)
                    DO UPDATE SET
                        syllabus_link = EXCLUDED.syllabus_link,
                        syllabus_year = EXCLUDED.syllabus_year,
                        created_at = EXCLUDED.created_at,
                        updated_at = EXCLUDED.updated_at
                    """,
                    (file_name, file["webViewLink"], year, file["createdTime"], file["modifiedTime"])
                )
                
<<<<<<< HEAD
                
                #search for folder with the term
                
=======
                #remove parentid
                file = service.files().get(fileId=file["id"], fields="parents").execute()
                previous_parents = ",".join(file.get("parents"))
                
                # retrieve folder with smester and year name
                success_records.append(file_name)

>>>>>>> a2169b0a177ac98deec8b5e93a6c828a527bced8
        
        return self.report(faulty_records,success_records,service)

    def move_files(file,service,match):
        
        foldername_pattern = ["FALL","SPRING","SUMMER","WINTER"] 
        
         #remove parentid
        file = service.files().get(fileId=file["id"], fields="parents").execute()
        previous_parents = ",".join(file.get("parents"))
        
        # retrieve folder with smester and year name
        dict_term = dict(zip(match.group("Term").split("|"),foldername_pattern))
        
        #formulate the wanted title
        if term := dict_term[dict_term] is not None:
            title = term + match.group("year")
            
        #search for folder with name and return its id
        new_parent_id = (service.files().get().list(q="fullText contains '"{title}"'" fields="id").execute())
        #update the id
        file = (service.files().update(
            fileId = file["id"],
            addParents=new_parent_id
            removeParents=previous_parents,
            fields="id,parents"
            )
            .execute()
        )
        
        #confirm it matches
        folder_name = (service.files().get(fileId = file["id"], fields="parent")
        
        #move file into folder with id
        pass 

    def report(self, failed_records, success_records, service):

        # 1. Build report content
        report_content = [
            f"UniSource Syllabus Validation Report",
            f"Generated: {datetime.now()}",
            f"\nSuccessful Records: {len(success_records)}",
            f"Failed Records: {len(failed_records)}",
            "\n--- SUCCESSFUL FILES ---"
        ]

        for record in success_records:
            report_content.append(record)

        report_content.append("\n--- FAILED FILES ---")

        for filename, message in failed_records:
            report_content.append(f"{filename}: {message}")

        content = "\n".join(report_content)

        # 2. Prepare file for upload
        media = MediaIoBaseUpload(
            BytesIO(content.encode("utf-8")),
            mimetype="text/plain",
            resumable=True
        )

        file_metadata = {
            "name": f"validation_report_{datetime.now():%Y%m%d_%H%M%S}.txt",
            "mimeType": "text/plain",
            "parents": [os.getenv("UPLOAD_FOLDER_ID")]
        }

        # 3. Upload report to Google Drive
        result = (
            service.files()
            .create(
                body=file_metadata,
                media_body=media,
                fields="id, name, webViewLink"
            )
            .execute()
        )

        return result


        
        
        
        
        
        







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
        creds = service_account.Credentials.from_service_account_file(KEY_PATH, scopes=SCOPES)
        DRIVE = build("drive", "v3", credentials=creds)
        
        #returns the unisource folder 
        UPLOAD_FOLDER = os.getenv("UPLOAD_FOLDER_ID")
        files = DRIVE.files().list(
        q=f"'{UPLOAD_FOLDER}' in parents and trashed = false"
        ).execute().get('files', [])
        
        return files 
    
    def validatiob(self,files): 
        
        #regex expression
        filename_pattern = re.compile ( r"\A(?P<dept>[A-Za-z]{3,5})[-_]?(?P<Course>\d{3,5})[-_](?P<term>FA|SPR|SU|WIN)(?P<year>\d{2})[-_](?P<First_name>[A-Za-z]+)([-_](?P<Last_name>[a-zA-Z]+))?\.(?P<text>pdf)\Z" ) 
        
        #recursively go through each file and compare 
        #TODO: Check which tage was messed up in
        #TODO: Check to see if course and section exist
        #TODO: Load into database table syllabi 
        
    def report(failed_files):
        #list for success for files that pass
        #List files that fail
        #Move them into designated folder
        pass
        
        
        
        
        







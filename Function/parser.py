from pathlib import Path 
import openpyxl
import pandas as pd 

workbook_path = Path(__file__).with_name("Mock-Data.xlsx")
DATA_FILE = "../Data/Mock-Data-2.xlsx"

# read the excel workbook 
workbook = openpyxl.load_workbook(DATA_FILE)


from pathlib import Path 
import openpyxl
import pandas as pd 

DATA_FILE = "../Data/Mock-Data-2.xlsx"

sheet_obj = pd.read_excel(DATA_FILE,sheet_name="Course_Sections_Raw",skiprows=[0,2])

row =sheet_obj.max
column =sheet_obj.max(axis=0)

for i in range(1,sheet_obj.max_row+1): 
    print("\n")
    print("Row", i, "data :")
    
    for j in range(1,sheet_obj.max_column+1): 
        cell_obj =sheet_obj.cell(row=i, column=j) 
        print(cell_obj.value, end=" ")
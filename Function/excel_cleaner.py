"""_summary_
Struggles: I struggled to think of th ebigger pictures and understanding how to connect the smaller functionality into a fully integrated piece
Success: I was able to successfully test, validating individual pieces of functionality

Returns:
    _type_: A cleaned worksheet that removed faulty records of invalid dates, missing information and incorrect types
    
    Description: It validates one row at a time, check each cell value, if one cell_value is incorrect the entire row is faulty
"""

from openpyxl import load_workbook, Workbook
from datetime import datetime
import re

# -------------------------------
# Configuration
# -------------------------------

PATH = '../Data/Mock-Data-2.xlsx'

FAULTY_EXPRESS = re.compile(r"(?i:TBD|unknown)")

DATE_TEMP = ["%m/%d/%Y","%d/%m/%Y", "%Y-%m-%d"]


# -------------------------------
# Workbook Preparation
# -------------------------------

def load_excel(path):
    try:
        old_wb = load_workbook(path, data_only=True)
    except FileNotFoundError as e:
        return "File cannot be found or read from",e
    old_ws = old_wb['Course_Sections_Raw']

    clean_wb = Workbook()
    clean_ws = clean_wb.active
    
    clean_ws.append([
    "course_sections",
    "course_registration_number",
    "course_subject_code",
    "course_number",
    "course_name",
    "season",
    "faculty_number",
    "faculty_first_name",
    "faculty_last_name",
    "date_of_birth"
    ])

    return clean_wb, clean_ws, old_ws


def prepare_worksheet(ws):
    # Remove unnecessary rows
    ws.delete_rows(1, amount=3)

    # Unhide rows
    for row, dim in ws.row_dimensions.items():
        if dim.hidden:
            dim.hidden = False

    return ws


# -------------------------------
# Duplicate Handling and Removal of Incorrect Cells
# -------------------------------

def remove_duplicates(clean_ws, old_ws, faulty_records):

    for row in old_ws.iter_rows():

        cleaned_row = [
            #remove trailing or leading white space
            cell.value.replace('\ufffd','').replace('\xa0','').strip()
            if isinstance(cell.value, str) else cell.value
            for cell in row
        ]

        valid_row = True

        for cell in row:

            # Check for empty cells
            if cell.value is None:
                valid_row = False
                break


            # Check for TBD and Unknown
            elif isinstance(cell.value, str) and FAULTY_EXPRESS.search(cell.value):
                valid_row = False
                break

            # Integer validation: course_number
            elif cell.column == 2 or cell.column == 4:
                try:
                    #check if u can convert the cell into an int in those columns and remove commas before conversion
                    if isinstance(cell.value,str):
                        cell.value = cell.value.replace(',','') 
                        cleaned_row[cell.column - 1] = int(
                            cleaned_row[cell.column - 1]
                        )
                except (ValueError, TypeError):
                    valid_row = False
                    break


            # Date validation: date_of_birth
            elif cell.column == 10:
                
                #cell is not date object check for following format
                if not cell.is_date:

                    for date_string in DATE_TEMP:
                        try:
                            date = datetime.strptime(str(cell.value), date_string)
                            cleaned_row[cell.column - 1] = date.strftime("%Y-%m-%d")
                            
                            break
                        except ValueError:
                            continue
                       
                    else:   
                        valid_row = False
                        break

                else:
                    cleaned_row[cell.column - 1] = cell.value.strftime("%Y-%m-%d")
                        



        # Check for duplicate CRNs (column A)
        if valid_row:
            if any(
                #check crn of cleaned row and search through each clean row crn of new file
                cleaned_row[1] == clean_row[1]
                for clean_row in clean_ws.iter_rows(values_only=True)
            ):
                valid_row = False
                


        # Append valid rows or store faulty rows
        if valid_row:
            clean_ws.append(cleaned_row)

        else:
            invalidation(cell, old_ws, faulty_records)

    return clean_ws


# -------------------------------
# Capitalization
# -------------------------------

def standardize_capitalization(clean_ws):

    for cell in clean_ws["F"]:
        if isinstance(cell.value, str):
            cell.value = cell.value.upper()

    for column in ("E","H","I"):
        for cell in clean_ws[column]:
            if isinstance(cell.value, str):
                cell.value = cell.value.title()


    return clean_ws


# -------------------------------
# Storing Invalid Records
# -------------------------------

def invalidation(cell_obj, old_ws, faulty_records):

    # Confirm entry does not exist already
    key = (cell_obj.row)

    if key not in faulty_records:
        faulty_records[key] = tuple(
            cell.value for cell in old_ws[cell_obj.row]
        )


# -------------------------------
# Main Processing Function
# -------------------------------

def process_excel():

    clean_wb, clean_ws, old_ws = load_excel(PATH)

    faulty_records = {}

    prepare_worksheet(old_ws)

    remove_duplicates(clean_ws, old_ws, faulty_records)

    standardize_capitalization(clean_ws)

    
    for row in faulty_records:
        print(row, faulty_records[row])

    clean_wb.save('../Data/Cleaned_Data.xlsx')
    
    # for row in clean_ws.iter_rows(values_only=True):
    #     print(row)
    

    return clean_wb


process_excel()

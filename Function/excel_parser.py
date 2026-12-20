
from openpyxl import load_workbook, Workbook
from datetime import datetime
import re

# -------------------------------
# Configuration
# -------------------------------

PATH = '../Data/Mock-Data-2.xlsx'

FAULTY_EXPRESS = re.compile(r"(?i:TBD|unknown)")

DATE_TEMP = re.compile(
    r"(?P<Month>...)"  # Your date expression
)


# -------------------------------
# Workbook Preparation
# -------------------------------

def load_excel(path):
    wb = load_workbook(path, data_only=True)
    ws = wb['Course_Sections_Raw']
    clean_wb = Workbook()
    clean_ws = clean_wb.active
    return clean_ws, ws


def prepare_worksheet(ws):
    # Remove unnecessary rows
    ws.delete_rows(1, amount=3)

    # Unhide rows
    for row, dim in ws.row_dimensions.items():
        if dim.hidden:
            dim.hidden = False

    return ws


# -------------------------------
# Duplicate Handling and Removal of Incorrect cells
# -------------------------------

def clean_ws(clean_ws, ws, faulty_records):

    for row in ws.iter_rows(values_only=True):

        cleaned_row = tuple(
            cell.strip().replace(',', '').replace('.', '') if isinstance(cell, str) else cell
            for cell in row
        )

        valid_row = True

        for cell in row:

            # Check for empty cells
            if cell is None:
                invalidation(cell, ws, faulty_records)
                valid_row = False

            # Check for TBD and Unknown
            elif isinstance(cell, str) and FAULTY_EXPRESS.search(cell):
                invalidation(cell, ws, faulty_records)
                valid_row = False

        if valid_row:
            if not any(cleaned_row[1] == clean_row[1] for clean_row in clean_ws.iter_rows(values_only=True)):
                clean_ws.append(cleaned_row)

    return clean_ws


# -------------------------------
# Capitalization
# -------------------------------

def standardize_capitalization(ws):

    for cell in ws["C"]:
        if isinstance(cell.value, str):
            cell.value = cell.value.upper()

    for cell in ws["F"]:
        if isinstance(cell.value, str):
            cell.value = cell.value.capitalize()

    return ws


# -------------------------------
# Data Cleaning and Validation
# -------------------------------

def clean_data_types(ws, faulty_records):

    for row in ws.iter_rows():

        for cell in row:

            # Integer conversion
            if cell.column in [1, 2, 4]:
                if isinstance(cell.value, str):
                    try:
                        cell.value = int(cell.value)
                    except ValueError:
                        invalidation(cell, ws, faulty_records)
                        continue

            # Remove commas
            elif isinstance(cell.value, str) and ',' in cell.value:
                cell.value = cell.value.replace(',', '')

    return faulty_records


# -------------------------------
# Date Validation
# -------------------------------

def validate_dates(ws, faulty_records):

    for cell in ws["J"]:

        if cell.is_date:
            
            continue

        match = re.fullmatch(DATE_TEMP, str(cell.value))

        if match:
            # Convert date into standardized format
            pass

        else:
            invalidation(cell, ws, faulty_records)

    return faulty_records


# -------------------------------
# Storing Invalid Records
# -------------------------------

def invalidation(cell_obj, ws, faulty_records):

    # Confirm entry does not exist already
    key = (cell_obj.row, cell_obj.column)

    if key not in faulty_records:
        faulty_records[key] = tuple(
            cell.value for cell in ws[cell_obj.row]
        )


# -------------------------------
# Main Processing Function
# -------------------------------

def process_excel():

    clean_ws, ws = load_excel(PATH)

    faulty_records = {}

    prepare_worksheet(ws,clean_ws)

    remove_duplicates(ws)

    standardize_capitalization(ws)

    clean_data_types(ws, faulty_records)

    validate_dates(ws, faulty_records)

    for row in faulty_records:
        print(row, faulty_records[row])

    return wb


process_excel()

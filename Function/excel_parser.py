
from openpyxl import load_workbook
from ordered_set import OrderedSet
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
    return wb, ws


def prepare_worksheet(ws):
    # Remove unnecessary rows
    ws.delete_rows(1, amount=3)

    # Unhide rows
    for row, dim in ws.row_dimensions.items():
        if dim.hidden:
            dim.hidden = False

    return ws


# -------------------------------
# Duplicate Handling
# -------------------------------

def remove_duplicates(ws):

    unique_rows = OrderedSet()
    replaced = [',','.']
    
    for row in ws.iter_rows(values_only=True):

        cleaned_row = tuple(
            #can chain methods
            cell.strip().replace(replaced, '') if isinstance(cell, str) else cell
            for cell in row
        )

        unique_rows.add(cleaned_row)

    ws.delete_rows(1, ws.max_row)

    for row in unique_rows:
        ws.append(row)

    return ws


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

            # Check for empty cells
            if cell.value is None:
                invalidation(cell, ws, faulty_records)
                continue

            # Check for TBD and Unknown
            if isinstance(cell.value, str) and FAULTY_EXPRESS.search(cell.value):
                invalidation(cell, ws, faulty_records)
                continue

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

        if cell.value is None:
            invalidation(cell, ws, faulty_records)
            continue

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

    wb, ws = load_excel(PATH)

    faulty_records = {}

    prepare_worksheet(ws)

    remove_duplicates(ws)

    standardize_capitalization(ws)

    clean_data_types(ws, faulty_records)

    validate_dates(ws, faulty_records)

    for row in faulty_records:
        print(row, faulty_records[row])

    return wb


process_excel()

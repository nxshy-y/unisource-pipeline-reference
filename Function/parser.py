from openpyxl import load_workbook
from ordered_set import OrderedSet
import re 

# TODO: save and write into a new file
#deleting is slow and expensive
#needs [] otherwise this list compreghension is a expression
# print([cell.value for cell in ws[hidden_rows[0]]])
#flatten out multi-dimensional arrays and then use any to check for an instance of a value

def process_excel(): 
    PATH = '../Data/Mock-Data-2.xlsx'
    # ensures we are not reading in the formulas
    wb = load_workbook(PATH, data_only=True)
    ws = wb['Course_Sections_Raw']
    
    faulty_records = []
    faulty_express = re.compile(r"(?i:TBD|unknown)")
    # TODO: Change rehex to ensure date is in a valid range 
    date_temp = re.compile(r"(?P<Month>\d[2-9]|1[0-2]?)[_\\](?P<Day>\d[0-3][0-9])[_\\](?P<Year>\d )")

    # row numbers shift 
    ws.delete_rows(1,amount=3)
            
    for row,dim in ws.row_dimensions.items():
        if dim.hidden == True:
            #change to false
            dim.hidden = False
            
    #handle duplicate records
    unique_rows = OrderedSet()

    #main issue .strip isn't modifying the row 
    
    for row in ws.iter_rows(values_only=True):      
        cleaned_row = tuple( cell.strip() if isinstance(cell,str) else cell for cell in row)
        #when u define value true in rows, it returns values as a tuple, need to define it as celll.value so it is reeturned with mutable values
        # strip is used for trailing and beginning white spaces    
        unique_rows.add(cleaned_row) 
        
        #if any row contains this value compare to regex
        
    #handling uneven capitals   
    # delete all rows   
    ws.delete_rows(1, ws.max_row)
    
    for row in unique_rows:
        ws.append(row)
    
    # for row in ws.iter_rows(values_only=True):
    #     print(row)
    temp_list = list(cell.value for cell in ws["C"])
    
    #passing a reference of the function not calling it yet
    # upper reference function upper() executes function
    temp_list = list(map(str.upper,temp_list))
        
    for new_value, old_value in zip(temp_list,ws["C"]):
        old_value.value = new_value
    
    temp_list = list(cell.value for cell in ws["F"])
    temp_list = list(map(str.capitalize,temp_list))
    
    for new_value, old_value in zip(temp_list, ws["F"]):
        old_value.value = new_value
        
    #removing broken types 
    for row in ws.iter_rows():
        for cell in row:
            # for iterables without the bracket it would iterate through 
            re_string = " ".join( [str(cell) if not isinstance(cell,str) else cell ])
            # not cell can take account for 0, False or empty strings
            if re.search(faulty_express,re_string) or cell is None:
                faulty_records.append(row)
             
            #cell.column returns the column as an int   
            if cell.column in [1,2,4]:
                if isinstance(cell.value,str): cell.value = int(cell.value) 
            else:
                #evaluates conditions left to right
                if isinstance(cell.value,str) and ',' in cell.value :
                    # removing commas
                    cell.value = cell.value.replace(',', '')
            #use walrus operator to assign a variable in an expression
            #variable in a condition or loop are accessible even outside of it
            if not cell.is_date and (match := re.fullmatch(date_temp, str(cell.value))) :
                #use format to enforce
                date_format = "{year:}-{month:}-{day:}"
                cell.value = date_format.format(year = match.group("year"), month = match.group("month"), day = match.group("day"))
            else:
                faulty_records.append(row)
        
    
    for row in faulty_records:
        print(row)
        
                
                
                
                
            
    # reference: another way to access the object
    # shallow copy:an outer object that can still change the original one
    # deep copu: a new object    
    
    

    
   
    
    
                
            
            
        
        
  
    
    
    
    
    
        
    
    
  
    
    
    

    
    
    

  
    

    
        
process_excel()            
            
            
            
                

           
            
            
            
            
        
    
    
    



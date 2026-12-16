from pathlib import Path 
from openpyxl import Workbook, load_workbook
from ordered_set import OrderedSet

# TO DO:
# Create a new excel file workbook
# Start writing each row value, if null or none value detected erase row
# check fo duplicate if (id) ++ id, delete row 
# enforce value checks as you iterate 

#needs [] otherwise this list compreghension is a expression
# print([cell.value for cell in ws[hidden_rows[0]]])
#flatten out multi-dimensional arrays and then use any to check for an instance of a value

def process_excel(): 
    PATH = '../Data/Mock-Data-2.xlsx'
    wb = load_workbook(PATH)
    ws = wb['Course_Sections_Raw']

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
        

 
    
        
    
    
  
    
    
    

    
    
    

  
    

    
        
process_excel()            
            
            
            
                

           
            
            
            
            
        
    
    
    



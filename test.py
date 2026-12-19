import re 

course_record = ("CSE 216", "Software Engineering", "Unknown", 3, "Fall 2026", "TBD")
# ^ the word exists in the start of the string and $ is it exists at the end of the string
faulty_express = re.compile(r"(?i:TBD|unknown)")

# convert to a string 
re_string = " ".join( str(cell) if not isinstance(cell,str) else cell for cell in course_record )
print(re_string)
# print(re.search(faulty_express,re_string))


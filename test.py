import re 

#string are immutable
course_record = [6, 41101, 'STAT', 230, 'Probability & Statistical Inference\xa0 ', 'spring', 2006, 'Gregory', 'Okafor', 29540]
# ^ the word exists in the start of the string and $ is it exists at the end of the string

#loop through
for cell in course_record:
    try:
        
        cell = cell.replace('\xa0','')
    except AttributeError:
        continue
    if isinstance(cell,int):
        cell -= 1

print(course_record)


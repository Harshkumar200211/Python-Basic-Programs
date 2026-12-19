# 175_CSV_Write_Read
import csv
from pathlib import Path
path=Path('students.csv')
with path.open('w',newline='',encoding='utf-8') as file:
    writer=csv.writer(file)
    writer.writerow(['Name','Marks'])
    writer.writerow(['Aman',85])
with path.open(newline='',encoding='utf-8') as file:
    for row in csv.reader(file):
        print(row)

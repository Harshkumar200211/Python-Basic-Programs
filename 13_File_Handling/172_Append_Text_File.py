# 172_Append_Text_File
from pathlib import Path
path=Path('notes.txt')
text=input('Enter text to append: ')
with path.open('a',encoding='utf-8') as file:
    file.write(text+'\n')
print('Text appended')

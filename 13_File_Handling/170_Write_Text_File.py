# 170_Write_Text_File
from pathlib import Path
path=Path('notes.txt')
text=input('Enter text to save: ')
path.write_text(text,encoding='utf-8')
print('File saved:',path.resolve())

# 177_Safe_File_Read
from pathlib import Path
path=Path(input('Enter file name: '))
try:
    print(path.read_text(encoding='utf-8'))
except FileNotFoundError:
    print('File not found')
except OSError as error:
    print('Unable to read file:',error)

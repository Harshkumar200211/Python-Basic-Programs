# 176_File_Exists
from pathlib import Path
path=Path(input('Enter file name: '))
print('File exists' if path.is_file() else 'File does not exist')

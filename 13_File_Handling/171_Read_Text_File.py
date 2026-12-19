# 171_Read_Text_File
from pathlib import Path
path=Path('notes.txt')
if path.exists():
    print(path.read_text(encoding='utf-8'))
else:
    print('notes.txt not found. Run the write example first.')

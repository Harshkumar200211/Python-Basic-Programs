# 179_Rename_File
from pathlib import Path
old=Path(input('Current file name: '))
new=Path(input('New file name: '))
if old.is_file() and not new.exists():
    old.rename(new)
    print('File renamed')
else:
    print('Source missing or destination already exists')

# 173_Count_Lines
from pathlib import Path
path=Path(input('File name: '))
if path.is_file():
    print('Line count:',len(path.read_text(encoding='utf-8').splitlines()))
else:
    print('File not found')

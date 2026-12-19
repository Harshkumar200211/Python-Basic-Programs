# 174_Count_Words
from pathlib import Path
path=Path(input('File name: '))
if path.is_file():
    print('Word count:',len(path.read_text(encoding='utf-8').split()))
else:
    print('File not found')

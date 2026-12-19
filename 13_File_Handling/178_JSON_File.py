# 178_JSON_File
import json
from pathlib import Path
data={'name':'Aman','course':'BCA','marks':85}
path=Path('student.json')
path.write_text(json.dumps(data,indent=4),encoding='utf-8')
loaded=json.loads(path.read_text(encoding='utf-8'))
print('JSON data:',loaded)

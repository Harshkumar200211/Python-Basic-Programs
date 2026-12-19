# 198_JSON_Encode_Decode
import json
name=input('Name: ')
course=input('Course: ')
data={'name':name,'course':course}
encoded=json.dumps(data)
print('JSON string:',encoded)
print('Decoded object:',json.loads(encoded))

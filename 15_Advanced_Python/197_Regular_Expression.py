# 197_Regular_Expression
import re
text=input('Enter text: ')
pattern=input('Enter word/pattern to search: ')
try:
    matches=re.findall(pattern,text)
    print('Matches:',matches)
    print('Match count:',len(matches))
except re.error as error:
    print('Invalid regular expression:',error)

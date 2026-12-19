# 128_Remove_Punctuation
import string
text=input('Enter text: ')
print('Without punctuation:',text.translate(str.maketrans('','',string.punctuation)))

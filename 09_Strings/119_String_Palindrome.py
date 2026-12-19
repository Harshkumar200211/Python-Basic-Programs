# 119_String_Palindrome
text=input('Enter text: ')
clean=text.replace(' ','').lower()
print('Palindrome' if clean==clean[::-1] else 'Not a palindrome')

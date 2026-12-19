# 075_Palindrome_Number
n=input('Enter a non-negative integer: ').strip()
if n.isdigit():
    print('Palindrome' if n==n[::-1] else 'Not a palindrome')
else:
    print('Enter a non-negative integer')

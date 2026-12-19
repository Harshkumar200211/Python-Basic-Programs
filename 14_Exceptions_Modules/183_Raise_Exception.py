# 183_Raise_Exception
age=int(input('Enter age: '))
if age<0:
    raise ValueError('Age cannot be negative')
print('Age:',age)

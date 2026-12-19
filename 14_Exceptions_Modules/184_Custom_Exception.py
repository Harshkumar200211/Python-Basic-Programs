# 184_Custom_Exception
class InvalidAgeError(Exception):
    pass
age=int(input('Enter age: '))
if age<18:
    raise InvalidAgeError('Age must be at least 18')
print('Eligible')

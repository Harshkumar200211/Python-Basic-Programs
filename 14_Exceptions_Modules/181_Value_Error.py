# 181_Value_Error
try:
    number=int(input('Enter an integer: '))
    print('Integer:',number)
except ValueError:
    print('Invalid input: please enter an integer')

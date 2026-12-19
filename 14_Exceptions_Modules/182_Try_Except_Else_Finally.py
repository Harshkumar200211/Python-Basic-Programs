# 182_Try_Except_Else_Finally
try:
    number=int(input('Enter an integer: '))
except ValueError:
    print('Invalid integer')
else:
    print('Square:',number*number)
finally:
    print('Program finished')

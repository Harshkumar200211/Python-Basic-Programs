# 180_Zero_Division
try:
    a=float(input('Numerator: '))
    b=float(input('Denominator: '))
    print('Result:',a/b)
except ZeroDivisionError:
    print('Cannot divide by zero')

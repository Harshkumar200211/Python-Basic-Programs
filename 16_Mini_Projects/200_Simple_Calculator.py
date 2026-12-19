# 200_Simple_Calculator
def calculate(a,operator,b):
    if operator=='+':
        return a+b
    if operator=='-':
        return a-b
    if operator=='*':
        return a*b
    if operator=='/':
        return 'Cannot divide by zero' if b==0 else a/b
    return 'Invalid operator'
a=float(input('First number: '))
operator=input('Operator (+,-,*,/): ')
b=float(input('Second number: '))
print('Result:',calculate(a,operator,b))

# 049_Simple_Calculator
a=float(input('First number: '))
operator=input('Operator (+,-,*,/): ')
b=float(input('Second number: '))
if operator=='+':
    result=a+b
elif operator=='-':
    result=a-b
elif operator=='*':
    result=a*b
elif operator=='/' and b!=0:
    result=a/b
else:
    result='Invalid operator or division by zero'
print('Result:',result)

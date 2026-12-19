# 059_Factorial
n=int(input('Enter a non-negative integer: '))
if n<0:
    print('Factorial is not defined for negative integers')
else:
    result=1
    for value in range(2,n+1):
        result*=value
    print('Factorial:',result)

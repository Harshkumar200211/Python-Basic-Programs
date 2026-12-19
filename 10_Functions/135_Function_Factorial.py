# 135_Function_Factorial
def factorial(n):
    if n<0:
        return None
    result=1
    for value in range(2,n+1):
        result*=value
    return result
n=int(input('Enter a non-negative integer: '))
print('Factorial:',factorial(n))

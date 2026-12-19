# 139_Recursive_Factorial
def factorial(n):
    if n<0:
        return None
    if n<=1:
        return 1
    return n*factorial(n-1)
n=int(input('Enter a non-negative integer: '))
print('Factorial:',factorial(n))

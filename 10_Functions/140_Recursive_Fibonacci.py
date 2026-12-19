# 140_Recursive_Fibonacci
def fibonacci(n):
    if n<=1:
        return n
    return fibonacci(n-1)+fibonacci(n-2)
terms=int(input('Number of terms (0-30): '))
if 0<=terms<=30:
    print([fibonacci(i) for i in range(terms)])
else:
    print('Enter a value from 0 to 30')

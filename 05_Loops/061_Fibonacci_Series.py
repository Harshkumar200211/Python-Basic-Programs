# 061_Fibonacci_Series
terms=int(input('Number of Fibonacci terms: '))
a,b=0,1
if terms<0:
    print('Enter a non-negative count')
else:
    for _ in range(terms):
        print(a,end=' ')
        a,b=b,a+b
    print()

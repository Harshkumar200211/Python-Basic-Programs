# 077_Perfect_Number
n=int(input('Enter a positive integer: '))
total=sum(d for d in range(1,n) if n%d==0) if n>0 else 0
print('Perfect number' if n>1 and total==n else 'Not a perfect number')

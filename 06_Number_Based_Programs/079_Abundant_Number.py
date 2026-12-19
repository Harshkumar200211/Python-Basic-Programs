# 079_Abundant_Number
n=int(input('Enter a positive integer: '))
total=sum(d for d in range(1,n) if n%d==0) if n>0 else 0
print('Abundant number' if total>n else 'Not an abundant number')

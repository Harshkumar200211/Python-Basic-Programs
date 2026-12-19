# 080_Deficient_Number
n=int(input('Enter a positive integer: '))
total=sum(d for d in range(1,n) if n%d==0) if n>0 else 0
print('Deficient number' if 0<n and total<n else 'Not a deficient number')

# 084_Factors_Of_Number
n=int(input('Enter a positive integer: '))
if n>0:
    print('Factors:',[d for d in range(1,n+1) if n%d==0])
else:
    print('Enter a positive integer')

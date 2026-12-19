# 055_Sum_1_To_N
n=int(input('Enter a positive integer: '))
if n<1:
    print('Enter a positive integer')
else:
    print('Sum:',sum(range(1,n+1)))

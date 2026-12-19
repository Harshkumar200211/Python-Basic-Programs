# 193_Recursive_Sum
def recursive_sum(n):
    if n<=0:
        return 0
    return n+recursive_sum(n-1)
n=int(input('Enter a non-negative integer: '))
if n<0:
    print('Enter a non-negative integer')
else:
    print('Sum:',recursive_sum(n))

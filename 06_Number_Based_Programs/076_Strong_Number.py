# 076_Strong_Number
import math
n=int(input('Enter a non-negative integer: '))
if n<0:
    print('Enter a non-negative integer')
else:
    total=sum(math.factorial(int(d)) for d in str(n))
    print('Strong number' if total==n else 'Not a strong number')

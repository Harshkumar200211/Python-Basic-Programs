# 085_Coprime_Check
import math
a=int(input('First integer: '))
b=int(input('Second integer: '))
print('Coprime' if math.gcd(a,b)==1 else 'Not coprime')

# 185_Math_Module
import math
number=float(input('Enter a number: '))
if number>=0:
    print('Square root:',math.sqrt(number))
else:
    print('Square root requires a non-negative number')
print('Ceiling:',math.ceil(number))
print('Floor:',math.floor(number))

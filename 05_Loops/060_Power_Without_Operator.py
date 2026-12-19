# 060_Power_Without_Operator
base=int(input('Base: '))
exponent=int(input('Non-negative exponent: '))
if exponent<0:
    print('Enter a non-negative exponent')
else:
    result=1
    for _ in range(exponent):
        result*=base
    print('Power:',result)

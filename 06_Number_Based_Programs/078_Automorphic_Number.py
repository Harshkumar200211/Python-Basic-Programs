# 078_Automorphic_Number
n=int(input('Enter a non-negative integer: '))
print('Automorphic number' if n>=0 and str(n*n).endswith(str(n)) else 'Not an automorphic number')

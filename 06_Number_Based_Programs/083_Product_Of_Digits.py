# 083_Product_Of_Digits
n=abs(int(input('Enter an integer: ')))
product=1
for digit in str(n):
    product*=int(digit)
print('Product of digits:',product)

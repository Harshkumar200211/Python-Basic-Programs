# 086_Binary_To_Decimal
binary=input('Enter a binary number: ').strip()
if binary and all(bit in '01' for bit in binary):
    print('Decimal:',int(binary,2))
else:
    print('Invalid binary number')

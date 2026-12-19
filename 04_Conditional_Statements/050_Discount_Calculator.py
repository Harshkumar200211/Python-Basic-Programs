# 050_Discount_Calculator
amount=float(input('Purchase amount: '))
if amount<0:
    print('Invalid amount')
else:
    discount=amount*0.10 if amount>=1000 else amount*0.05 if amount>=500 else 0
    print('Discount:',discount)
    print('Payable:',amount-discount)

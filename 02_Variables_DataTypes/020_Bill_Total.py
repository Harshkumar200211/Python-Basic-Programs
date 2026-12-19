# 020_Bill_Total
price=float(input('Item price: '))
quantity=int(input('Quantity: '))
tax=float(input('Tax percentage: '))
subtotal=price*quantity
total=subtotal+subtotal*tax/100
print('Subtotal:',subtotal)
print('Bill total:',total)

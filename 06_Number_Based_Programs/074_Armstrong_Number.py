# 074_Armstrong_Number
n=int(input('Enter a non-negative integer: '))
digits=str(abs(n))
total=sum(int(d)**len(digits) for d in digits)
print('Armstrong number' if n>=0 and total==n else 'Not an Armstrong number')

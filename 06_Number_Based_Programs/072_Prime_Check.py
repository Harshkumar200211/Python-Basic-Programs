# 072_Prime_Check
n=int(input('Enter an integer: '))
prime=n>=2
if prime:
    for divisor in range(2,int(n**0.5)+1):
        if n%divisor==0:
            prime=False
            break
print('Prime' if prime else 'Not prime')

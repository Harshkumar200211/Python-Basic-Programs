# 081_Digital_Root
n=abs(int(input('Enter an integer: ')))
while n>=10:
    n=sum(int(d) for d in str(n))
print('Digital root:',n)

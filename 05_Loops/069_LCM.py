# 069_LCM
a=int(input('First integer: '))
b=int(input('Second integer: '))
if a==0 or b==0:
    print('LCM: 0')
else:
    x,y=abs(a),abs(b)
    while y:
        x,y=y,x%y
    print('LCM:',abs(a*b)//x)

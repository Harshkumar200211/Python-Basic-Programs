# 046_Triangle_Type
a=float(input('First side: '))
b=float(input('Second side: '))
c=float(input('Third side: '))
if min(a,b,c)<=0 or a+b<=c or a+c<=b or b+c<=a:
    print('Invalid triangle')
elif a==b==c:
    print('Equilateral triangle')
elif a==b or b==c or a==c:
    print('Isosceles triangle')
else:
    print('Scalene triangle')

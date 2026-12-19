# 145_Multiple_Returns
def calculate(a,b):
    return a+b,a-b,a*b
a=int(input('First number: '))
b=int(input('Second number: '))
total,difference,product=calculate(a,b)
print('Sum:',total,'Difference:',difference,'Product:',product)

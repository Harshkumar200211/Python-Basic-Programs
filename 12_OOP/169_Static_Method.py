# 169_Static_Method
class Calculator:
    @staticmethod
    def multiply(a,b):
        return a*b
a=int(input('First number: '))
b=int(input('Second number: '))
print('Product:',Calculator.multiply(a,b))

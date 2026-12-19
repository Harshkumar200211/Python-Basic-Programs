# 134_Function_Even_Odd
def is_even(number):
    return number%2==0
number=int(input('Enter an integer: '))
print('Even' if is_even(number) else 'Odd')

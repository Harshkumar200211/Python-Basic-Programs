# 071_Menu_Loop
while True:
    print('1. Add two numbers')
    print('2. Subtract two numbers')
    print('0. Exit')
    choice=input('Choose: ')
    if choice=='0':
        print('Goodbye')
        break
    if choice not in ('1','2'):
        print('Invalid choice')
        continue
    a=float(input('First number: '))
    b=float(input('Second number: '))
    print('Result:',a+b if choice=='1' else a-b)

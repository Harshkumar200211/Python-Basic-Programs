# 043_Grade_Calculator
marks=float(input('Enter marks (0-100): '))
if not 0<=marks<=100:
    print('Invalid marks')
elif marks>=90:
    print('Grade A')
elif marks>=75:
    print('Grade B')
elif marks>=60:
    print('Grade C')
elif marks>=40:
    print('Grade D')
else:
    print('Fail')

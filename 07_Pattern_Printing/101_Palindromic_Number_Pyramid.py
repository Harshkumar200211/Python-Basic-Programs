# 101_Palindromic_Number_Pyramid
rows=int(input('Rows (1-9): '))
if 1<=rows<=9:
    for row in range(1,rows+1):
        left=''.join(str(n) for n in range(1,row+1))
        print(' '*(rows-row)+left+left[-2::-1])
else:
    print('Enter rows from 1 to 9')

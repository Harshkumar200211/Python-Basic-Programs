# 099_Right_Aligned_Triangle
rows=int(input('Rows: '))
for row in range(1,rows+1):
    print(' '*(rows-row)+'*'*row)

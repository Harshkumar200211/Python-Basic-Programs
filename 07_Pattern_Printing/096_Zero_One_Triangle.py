# 096_Zero_One_Triangle
rows=int(input('Rows: '))
for row in range(1,rows+1):
    print(' '.join(str((row+col)%2) for col in range(1,row+1)))

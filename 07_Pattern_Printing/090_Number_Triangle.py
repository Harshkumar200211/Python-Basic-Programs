# 090_Number_Triangle
rows=int(input('Rows: '))
for row in range(1,rows+1):
    print(' '.join(str(n) for n in range(1,row+1)))

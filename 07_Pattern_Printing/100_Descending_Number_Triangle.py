# 100_Descending_Number_Triangle
rows=int(input('Rows: '))
for row in range(rows,0,-1):
    print(' '.join(str(n) for n in range(row,0,-1)))

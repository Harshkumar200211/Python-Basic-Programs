# 093_Inverted_Pyramid
rows=int(input('Rows: '))
for row in range(rows,0,-1):
    print(' '*(rows-row)+'* '*row)

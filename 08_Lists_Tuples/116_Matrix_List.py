# 116_Matrix_List
rows=int(input('Number of rows: '))
if rows<=0:
    print('Number of rows must be positive')
else:
    matrix=[]
    valid=True
    columns=None
    for i in range(rows):
        row=[int(x) for x in input(f'Row {i+1}: ').split()]
        if not row:
            print('Each row must contain at least one value')
            valid=False
            break
        if columns is None:
            columns=len(row)
        elif len(row)!=columns:
            print('All rows must have the same number of columns')
            valid=False
            break
        matrix.append(row)
    if valid:
        print('Matrix:')
        for row in matrix:
            print(row)

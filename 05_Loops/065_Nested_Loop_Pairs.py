# 065_Nested_Loop_Pairs
rows=int(input('Number of rows: '))
for row in range(1,rows+1):
    for column in range(1,row+1):
        print(f'({row},{column})',end=' ')
    print()

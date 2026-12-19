# 098_Hollow_Square
rows=int(input('Side length: '))
for r in range(rows):
    for c in range(rows):
        print('*' if r in (0,rows-1) or c in (0,rows-1) else ' ',end='')
    print()

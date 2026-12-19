# 091_Repeated_Number_Triangle
rows=int(input('Rows: '))
for row in range(1,rows+1):
    print(' '.join(str(row) for _ in range(row)))

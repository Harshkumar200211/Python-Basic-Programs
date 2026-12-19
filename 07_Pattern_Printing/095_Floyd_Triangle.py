# 095_Floyd_Triangle
rows=int(input('Rows: '))
number=1
for row in range(1,rows+1):
    for _ in range(row):
        print(number,end=' ')
        number+=1
    print()

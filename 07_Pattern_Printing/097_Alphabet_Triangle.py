# 097_Alphabet_Triangle
rows=int(input('Rows (1-26): '))
if 1<=rows<=26:
    for row in range(1,rows+1):
        print(' '.join(chr(64+col) for col in range(1,row+1)))
else:
    print('Enter rows from 1 to 26')

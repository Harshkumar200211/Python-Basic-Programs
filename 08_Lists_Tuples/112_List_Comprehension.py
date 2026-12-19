# 112_List_Comprehension
limit=int(input('Generate squares up to: '))
squares=[n*n for n in range(1,limit+1)]
print('Squares:',squares)

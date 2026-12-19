# 156_Set_Comprehension
limit=int(input('Create squares up to: '))
squares={n*n for n in range(1,limit+1)}
print('Square set:',squares)

# 108_Remove_Duplicates
values=input('Enter items: ').split()
unique=list(dict.fromkeys(values))
print('Without duplicates:',unique)

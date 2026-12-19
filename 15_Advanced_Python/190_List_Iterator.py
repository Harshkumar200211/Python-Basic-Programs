# 190_List_Iterator
values=[10,20,30,40]
iterator=iter(values)
print('First:',next(iterator))
print('Second:',next(iterator))
print('Remaining:',list(iterator))

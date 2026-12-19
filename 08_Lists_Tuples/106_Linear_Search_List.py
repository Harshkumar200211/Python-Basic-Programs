# 106_Linear_Search_List
values=input('Enter list items: ').split()
target=input('Search item: ')
if target in values:
    print('Found at index:',values.index(target))
else:
    print('Item not found')

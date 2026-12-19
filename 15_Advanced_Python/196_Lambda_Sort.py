# 196_Lambda_Sort
names=input('Enter names: ').split()
print('Sorted by length:',sorted(names,key=lambda name:len(name)))

# 195_Zip_Example
names=input('Enter names: ').split()
marks=[int(x) for x in input('Enter corresponding marks: ').split()]
if len(names)!=len(marks):
    print('Enter the same number of names and marks')
else:
    for name,mark in zip(names,marks):
        print(name,mark)

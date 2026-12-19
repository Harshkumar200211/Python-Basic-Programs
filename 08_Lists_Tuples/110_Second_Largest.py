# 110_Second_Largest
values=[int(x) for x in input('Enter integers: ').split()]
unique=sorted(set(values),reverse=True)
if len(unique)>=2:
    print('Second largest:',unique[1])
else:
    print('At least two distinct values are required')

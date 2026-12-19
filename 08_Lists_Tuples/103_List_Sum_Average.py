# 103_List_Sum_Average
values=[float(x) for x in input('Enter numbers: ').split()]
if values:
    print('Sum:',sum(values))
    print('Average:',sum(values)/len(values))
else:
    print('List is empty')

# 143_Filter_Even
values=[int(x) for x in input('Enter integers: ').split()]
print('Even numbers:',list(filter(lambda x:x%2==0,values)))

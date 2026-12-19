# 107_Count_Even_Odd_List
values=[int(x) for x in input('Enter integers: ').split()]
even=sum(x%2==0 for x in values)
print('Even count:',even)
print('Odd count:',len(values)-even)

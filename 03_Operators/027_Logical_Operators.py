# 027_Logical_Operators
age=int(input('Age: '))
has_id=input('Do you have an ID? (yes/no): ').lower()=='yes'
print('Entry allowed:',age>=18 and has_id)
print('Minor or no ID:',age<18 or not has_id)

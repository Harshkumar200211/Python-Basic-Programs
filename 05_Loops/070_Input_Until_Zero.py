# 070_Input_Until_Zero
total=0
while True:
    number=int(input('Enter a number (0 to stop): '))
    if number==0:
        break
    total+=number
print('Total:',total)

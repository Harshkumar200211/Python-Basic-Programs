# 186_Random_Module
import random
start=int(input('Range start: '))
end=int(input('Range end: '))
if start<=end:
    print('Random integer:',random.randint(start,end))
else:
    print('Start must not exceed end')

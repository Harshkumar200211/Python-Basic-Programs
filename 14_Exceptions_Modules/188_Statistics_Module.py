# 188_Statistics_Module
import statistics
values=[float(x) for x in input('Enter numbers: ').split()]
if values:
    print('Mean:',statistics.mean(values))
    print('Median:',statistics.median(values))
    if len(values)>1:
        print('Mode:',statistics.multimode(values))
else:
    print('No data entered')

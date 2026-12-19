# 073_Primes_In_Range
start=int(input('Start: '))
end=int(input('End: '))
for n in range(max(2,start),end+1):
    if all(n%d!=0 for d in range(2,int(n**0.5)+1)):
        print(n,end=' ')
print()

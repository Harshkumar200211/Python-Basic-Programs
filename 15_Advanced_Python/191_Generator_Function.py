# 191_Generator_Function
def count_up_to(limit):
    number=1
    while number<=limit:
        yield number
        number+=1
limit=int(input('Generate up to: '))
print('Generated values:',list(count_up_to(limit)))

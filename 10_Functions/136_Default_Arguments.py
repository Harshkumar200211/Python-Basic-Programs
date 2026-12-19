# 136_Default_Arguments
def greet(name,city='Kanpur'):
    print(name,'is from',city)
name=input('Name: ')
city=input('City (optional): ').strip()
greet(name,city or 'Kanpur')

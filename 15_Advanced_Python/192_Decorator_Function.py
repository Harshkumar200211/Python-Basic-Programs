# 192_Decorator_Function
def announce(function):
    def wrapper():
        print('Function is starting')
        function()
        print('Function has finished')
    return wrapper
@announce
def greet():
    print('Hello, Python')
greet()

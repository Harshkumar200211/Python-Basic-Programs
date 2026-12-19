# 166_Method_Overriding
class Animal:
    def sound(self):
        print('Animal makes a sound')
class Dog(Animal):
    def sound(self):
        print('Dog barks')
Animal().sound()
Dog().sound()

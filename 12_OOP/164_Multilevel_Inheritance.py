# 164_Multilevel_Inheritance
class Grandparent:
    def house(self):
        print('Family house')
class Parent(Grandparent):
    def car(self):
        print('Family car')
class Child(Parent):
    def laptop(self):
        print('Personal laptop')
child=Child()
child.house()
child.car()
child.laptop()

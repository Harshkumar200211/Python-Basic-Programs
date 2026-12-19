# 161_Student_Constructor
class Student:
    def __init__(self,name,roll):
        self.name=name
        self.roll=roll
    def display(self):
        print('Name:',self.name)
        print('Roll number:',self.roll)
name=input('Student name: ')
roll=input('Roll number: ')
Student(name,roll).display()

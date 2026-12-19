# 167_Class_Variable
class Employee:
    company='Vision Institute'
    def __init__(self,name):
        self.name=name
first=Employee('Aman')
second=Employee('Riya')
print(first.name,first.company)
print(second.name,second.company)

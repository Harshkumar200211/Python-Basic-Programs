# 163_Father_Son_Inheritance
class Father:
    def skills(self):
        print('Father knows gardening')
class Son(Father):
    def hobby(self):
        print('Son enjoys coding')
son=Son()
son.skills()
son.hobby()

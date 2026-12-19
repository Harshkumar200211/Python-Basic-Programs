# 168_Class_Method
class Counter:
    count=0
    def __init__(self):
        Counter.count+=1
    @classmethod
    def show_count(cls):
        print('Objects created:',cls.count)
Counter()
Counter()
Counter()
Counter.show_count()

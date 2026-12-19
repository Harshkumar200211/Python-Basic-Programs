# 165_Multiple_Inheritance
class Camera:
    def take_photo(self):
        print('Photo captured')
class Phone:
    def make_call(self):
        print('Calling...')
class SmartPhone(Camera,Phone):
    pass
device=SmartPhone()
device.take_photo()
device.make_call()

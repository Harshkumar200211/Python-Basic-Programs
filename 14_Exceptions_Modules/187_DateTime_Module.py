# 187_DateTime_Module
from datetime import datetime
now=datetime.now()
print('Current date and time:',now.strftime('%d-%m-%Y %H:%M:%S'))
print('Year:',now.year)
print('Month:',now.month)
print('Day:',now.day)

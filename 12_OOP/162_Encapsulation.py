# 162_Encapsulation
class BankAccount:
    def __init__(self,balance):
        self.__balance=balance
    def deposit(self,amount):
        if amount>0:
            self.__balance+=amount
        else:
            print('Deposit must be positive')
    def show_balance(self):
        print('Balance:',self.__balance)
account=BankAccount(1000)
amount=float(input('Deposit amount: '))
account.deposit(amount)
account.show_balance()

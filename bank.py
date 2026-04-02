

class Account:
    def __init__(self,name,balance,min_balance):
        self.name = name
        self.balance = balance
        self.min_balance = min_balance

    def deposite(self,amount):
        self.balance += amount
    
    def withdraw(self,amount):
        if self.balance-amount >= self.min_balance:
            self.balance -= amount
        else:
            print('you dont have enough balance')

    def __str__(self):
        return f"{self.name}'s Account',Balance: {self.balance}"


class Current(Account):
    def __init__(self,name,balance):
        super().__init__(name,balance,min_balance =-1000)

class Savings(Account):
    def __init__(self, name, balance):
        super().__init__(name, balance,min_balance = 0)

CA = Savings('adhil',500)
CA.deposite(1050)
CA.withdraw(1550)


print(CA)

CA.withdraw(1)
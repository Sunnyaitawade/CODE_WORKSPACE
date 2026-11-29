class BankAccount:
    def __init__(self,accNo,balance,accName):
        #Accept account number, account holder name and initial balance.
       self.accNo = accNo
       self.balance = balance
       self.accName = accName

    def deposite_money(self, amount):
        self.balance += amount
        print("Balance: ", self.balance)

    def withdraw_money(self, amount):
        self.balance -= amount
        print("Balance: ", self.balance)

    def display_balance(self):
        print(f"Account holder name :: {self.accNo} accountholder no :: {self.accNo} balance: ", self.balance)




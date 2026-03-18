class BankAccount :
    def __init__(self,account_no,balance = 0.0):
        self.account_no = account_no
        self.balance = balance
    def deposit(self,amount):
     if amount > 0:
        self.balance += amount
        print(f"Deposited:Rs{amount}. New.balance:{self.balance}")
     else:
        print("Deposit amount must be positive") 
    def withdraw(self,amount):
     if 0 < amount <= self.balance:
              self.balance -= amount
              print(f"withdraw:Rs{amount}. updated amount:{self.balance}") 
     elif amount > self.balance:
         print("Insufficient balance")
     else:
         print("Withdraw amountmust be positive")
    def check_balance(self):
             print(f"Account: {self.account_no} Balance: {self.balance}")
Account = BankAccount("Abc1258", 10000)

Account.deposit(500)
Account.withdraw(100)
Account.check_balance()
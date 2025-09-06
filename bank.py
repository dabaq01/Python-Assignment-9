"""
TASK: Create a BankAccount class.

Requirements:
1. Each account should have an owner name and a starting balance.
2. Provide a method to deposit money.
3. Provide a method to withdraw money (only if sufficient balance).
4. Provide a method to check current balance.

Example Usage:
    acc = BankAccount("Alice", 1000)
    acc.deposit(500)
    acc.withdraw(200)
    print(acc.get_balance())  # 1300
"""
#Create a BankAccount class
class BankAccount:
    def __init__(self, owner, starting_balance=0):
#Each account should have an owner name and a starting balance
        self.owner = owner
        self.balance = starting_balance

    def deposit(self, amount):
#Provide a method to deposit money
        if amount > 0:
            self.balance += amount
            return f"Deposited {amount}. New balance = {self.balance}"
        return "Deposit must be positive."

    def withdraw(self, amount):
#Provide a method to withdraw money (only if sufficient balance)
        if amount <= 0:
            return "Withdrawal amount must be positive."
        if amount > self.balance:
            return "Insufficient balance."
        self.balance -= amount
        return f"Withdrawal amount {amount}. New balance = {self.balance}"

    def get_balance(self):
#Provide a method to check current balance
        return self.balance

acc = BankAccount("Alice", 1000)
print(acc.deposit(500))
print(acc.withdraw(200))
print(acc.get_balance())

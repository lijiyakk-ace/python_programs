"""Represent a bank account and support deposits and withdrawals."""


class BankAccount:
    def __init__(self, name, account_number, account_type, balance=0.0):
        self.name = name
        self.account_number = account_number
        self.account_type = account_type
        self.balance = balance

    def deposit(self, amount):
        if amount <= 0:
            print("Deposit amount must be positive.")
            return
        self.balance += amount

    def withdraw(self, amount):
        if amount <= 0:
            print("Withdrawal amount must be positive.")
        elif amount > self.balance:
            print("Insufficient balance.")
        else:
            self.balance -= amount

    def display(self):
        print(f"Name: {self.name}")
        print(f"Account number: {self.account_number}")
        print(f"Account type: {self.account_type}")
        print(f"Balance: {self.balance:.2f}")


if __name__ == "__main__":
    account = BankAccount("Asha", "100200300", "Savings", 5000.0)
    account.deposit(1000.0)
    account.withdraw(750.0)
    account.display()

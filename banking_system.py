class BankAccount:
    def __init__(self, name, balance=0):
        self.name = name
        self.balance = balance
        self.history = []

    def deposit(self, amount):
        if amount > 0:
            self.balance += amount
            self.history.append("Deposited: " + str(amount))
            print("Deposit successful!")
        else:
            print("Invalid amount")

    def withdraw(self, amount):
        if 0 < amount <= self.balance:
            self.balance -= amount
            self.history.append("Withdrawn: " + str(amount))
            print("Withdrawal successful!")
        else:
            print("Insufficient balance")

    def show_balance(self):
        print("Account Holder:", self.name)
        print("Balance:", self.balance)

    def transaction_history(self):
        for item in self.history:
            print(item)


account = BankAccount("Customer", 1000)
account.deposit(500)
account.withdraw(200)
account.show_balance()
account.transaction_history()

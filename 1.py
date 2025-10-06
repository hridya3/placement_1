
class BankAccount:
    def __init__(self, account_number, initial_balance=0):
        self.account_number = account_number
        self.balance = initial_balance

    def deposit(self, amount):
        if amount > 0:
            self.balance += amount
            print("Deposited")
        else:
            print("Deposit atleast one rupee.")

    def withdraw(self, amount):
        if amount > 0:
            if self.balance >= amount:
                self.balance -= amount
                print("Withdrew")
            else:
                print("Insufficient funds.")

    def check_balance(self):
        print("Current balance")

class SavingsAccount(BankAccount):
    def __init__(self, account_number, initial_balance=0, interest_rate=0.01):
        super().__init__(account_number, initial_balance)
        self.interest_rate = interest_rate

    def add_interest(self):
        interest = self.balance * self.interest_rate
        self.balance += interest
        print("Interest added")

class CurrentAccount(BankAccount):
    def __init__(self, account_number, initial_balance=0, credit_limit=1000):
        super().__init__(account_number, initial_balance)
        self.credit_limit = credit_limit

    def withdraw(self, amount):
        if amount > 0:
            if self.balance + self.credit_limit >= amount:
                self.balance -= amount
                print("Withdrew")
            else:
                print("Withdrawal amount exceeds credit limit.")
        else:
            print("Withdrawal amount must be positive.")


account1 = BankAccount("12345")
account1.deposit(1000)
account1.withdraw(200)
account1.check_balance()
print("Account", account1.account_number, "balance:", account1.balance)


savings_account = SavingsAccount("67890", initial_balance=5000)
savings_account.deposit(1000)
savings_account.add_interest()
savings_account.check_balance()
print("Savings Account", savings_account.account_number, "balance:", savings_account.balance)


current_account = CurrentAccount("54321", initial_balance=2000)
current_account.deposit(500)
current_account.withdraw(3000) # This will use the overdraft
current_account.check_balance()
print("Current Account", current_account.account_number, "balance:", current_account.balance)
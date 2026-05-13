from Account import Account


class Savings(Account):

    def __init__(self, owner, balance=0):
        super().__init__(owner, balance)
        self.interest_rate = 0.02
        # Withdraw limit attribute
        self.withdraw_limit = 100

    def apply_interest(self):
        interest = self.get_balance() * self.interest_rate
        self.deposit(interest)
        print(f"Interest of {interest} applied. New balance: {self.get_balance()}")

    # Overridden withdraw method with improved error messages
    def withdraw(self, amount):
        if amount > self.withdraw_limit:
            print(f"Withdrawal exceeds limit of ${self.withdraw_limit}")
        elif amount > self.get_balance():
            print(f"Insufficient funds. Available balance: ${self.get_balance()}")
        else:
            super().withdraw(amount)
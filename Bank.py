class BankAccount:
    def __init__(self, account_number, balance):
        self.__account_number = account_number   # private
        self.__balance = balance                 # private

    def show_balance(self):
        print(f"Account number: {self.__account_number}, Balance: {self.__balance}")

    # Deposit money
    def deposit(self, amount):
        if amount > 0:
            self.__balance += amount
            print(f"Deposited {amount}")
        else:
            print("Invalid deposit amount")

    # Withdraw money
    def withdraw(self, amount):
        if amount <= self.__balance:
            self.__balance -= amount
            print(f"Withdrawn {amount}")
        else:
            print("Insufficient balance")

    # Getter for balance (optional)
    def get_balance(self):
        return self.__balance

# Create object
karan = BankAccount("12345", 1234)

karan.show_balance()
karan.deposit(500)
karan.show_balance()
karan.withdraw(200)
karan.show_balance()
karan.withdraw(2000)

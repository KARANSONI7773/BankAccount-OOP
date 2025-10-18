# BankAccount OOP Project

This is a simple **Python project** demonstrating **Object-Oriented Programming (OOP)** concepts, specifically **Encapsulation**.

---

## Features

- Create a bank account with account number and balance.
- Deposit money safely.
- Withdraw money safely (cannot withdraw more than the balance).
- Private variables (`__account_number` and `__balance`) to protect sensitive data.
- Getter method to access balance.

---

## Example Usage

```python
from bank_account import BankAccount

account1 = BankAccount("12345", 1234)
account1.show_balance()
account1.deposit(500)
account1.withdraw(200)

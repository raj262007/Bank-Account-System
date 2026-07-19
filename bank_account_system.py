"""
Bank Account Management System
Phase 2 Project — Python Developer (PathForge AI)

Concepts demonstrated:
- OOP (Classes & Objects)
- Encapsulation (private attributes with __ prefix)
- Inheritance (SavingsAccount, CurrentAccount extend Account)
- Polymorphism (each account type calculates interest/limits differently)
- Custom Exceptions
- File I/O (transaction history saved to a text file)
"""

from datetime import datetime


# ───────────── Custom Exceptions ─────────────

class InsufficientBalanceError(Exception):
    """Raised when a withdrawal exceeds the available balance."""
    pass


class InvalidAmountError(Exception):
    """Raised when a deposit/withdrawal amount is zero or negative."""
    pass


# ───────────── Base Account Class ─────────────

class Account:
    def __init__(self, account_number, holder_name, balance=0):
        self.account_number = account_number
        self.holder_name = holder_name
        self.__balance = balance  # private attribute (encapsulation)

    def get_balance(self):
        return self.__balance

    def deposit(self, amount):
        if amount <= 0:
            raise InvalidAmountError("Deposit amount must be greater than zero.")
        self.__balance += amount
        self._log_transaction(f"Deposited ₹{amount}")
        print(f"₹{amount} deposited successfully. New balance: ₹{self.__balance}")

    def withdraw(self, amount):
        if amount <= 0:
            raise InvalidAmountError("Withdrawal amount must be greater than zero.")
        if amount > self.__balance:
            raise InsufficientBalanceError(
                f"Insufficient balance. Available: ₹{self.__balance}, Requested: ₹{amount}"
            )
        self.__balance -= amount
        self._log_transaction(f"Withdrew ₹{amount}")
        print(f"₹{amount} withdrawn successfully. New balance: ₹{self.__balance}")

    def _set_balance(self, new_balance):
        # protected helper for subclasses (e.g. interest credit)
        self.__balance = new_balance

    def _log_transaction(self, message):
        with open("transactions.txt", "a") as f:
            timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            f.write(f"[{timestamp}] Acc:{self.account_number} ({self.holder_name}) - {message}\n")

    def account_type(self):
        return "Generic Account"

    def __str__(self):
        return f"{self.account_type()} | {self.account_number} | {self.holder_name} | Balance: ₹{self.get_balance()}"


# ───────────── Savings Account (Inheritance) ─────────────

class SavingsAccount(Account):
    INTEREST_RATE = 0.04  # 4% annual interest

    def account_type(self):
        return "Savings Account"

    def apply_interest(self):
        interest = self.get_balance() * self.INTEREST_RATE
        self._set_balance(self.get_balance() + interest)
        self._log_transaction(f"Interest credited ₹{interest:.2f}")
        print(f"Interest of ₹{interest:.2f} credited. New balance: ₹{self.get_balance():.2f}")


# ───────────── Current Account (Inheritance) ─────────────

class CurrentAccount(Account):
    OVERDRAFT_LIMIT = 5000  # can go negative up to this limit

    def account_type(self):
        return "Current Account"

    def withdraw(self, amount):
        # Polymorphism: overriding withdraw() to allow overdraft
        if amount <= 0:
            raise InvalidAmountError("Withdrawal amount must be greater than zero.")
        if amount > self.get_balance() + self.OVERDRAFT_LIMIT:
            raise InsufficientBalanceError(
                f"Withdrawal exceeds overdraft limit of ₹{self.OVERDRAFT_LIMIT}."
            )
        self._set_balance(self.get_balance() - amount)
        self._log_transaction(f"Withdrew ₹{amount} (Current Account)")
        print(f"₹{amount} withdrawn successfully. New balance: ₹{self.get_balance()}")


# ───────────── Main Program (CLI Menu) ─────────────

def main():
    accounts = {}

    while True:
        print("\n===== Bank Account Management System =====")
        print("1. Create Account")
        print("2. Deposit")
        print("3. Withdraw")
        print("4. Check Balance")
        print("5. Apply Interest (Savings only)")
        print("6. View All Accounts")
        print("7. Exit")

        choice = input("Enter your choice: ").strip()

        try:
            if choice == "1":
                acc_num = input("Enter account number: ").strip()
                name = input("Enter holder name: ").strip()
                acc_type = input("Account type (savings/current): ").strip().lower()
                initial = float(input("Initial deposit amount: "))

                if acc_type == "savings":
                    accounts[acc_num] = SavingsAccount(acc_num, name, initial)
                elif acc_type == "current":
                    accounts[acc_num] = CurrentAccount(acc_num, name, initial)
                else:
                    print("Invalid account type.")
                    continue
                print(f"Account created: {accounts[acc_num]}")

            elif choice == "2":
                acc_num = input("Enter account number: ").strip()
                if acc_num not in accounts:
                    print("Account not found.")
                    continue
                amount = float(input("Enter deposit amount: "))
                accounts[acc_num].deposit(amount)

            elif choice == "3":
                acc_num = input("Enter account number: ").strip()
                if acc_num not in accounts:
                    print("Account not found.")
                    continue
                amount = float(input("Enter withdrawal amount: "))
                accounts[acc_num].withdraw(amount)

            elif choice == "4":
                acc_num = input("Enter account number: ").strip()
                if acc_num not in accounts:
                    print("Account not found.")
                    continue
                print(f"Balance: ₹{accounts[acc_num].get_balance()}")

            elif choice == "5":
                acc_num = input("Enter account number: ").strip()
                account = accounts.get(acc_num)
                if isinstance(account, SavingsAccount):
                    account.apply_interest()
                else:
                    print("Interest can only be applied to Savings Accounts.")

            elif choice == "6":
                if not accounts:
                    print("No accounts created yet.")
                for acc in accounts.values():
                    print(acc)

            elif choice == "7":
                print("Thank you for using the Bank System!")
                break

            else:
                print("Invalid choice. Try again.")

        except (InsufficientBalanceError, InvalidAmountError) as e:
            print(f"Transaction Error: {e}")
        except ValueError:
            print("Invalid input. Please enter a valid number.")
        except Exception as e:
            print(f"Unexpected error: {e}")


if __name__ == "__main__":
    main()

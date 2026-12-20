# Name      : Pukka Chandrashekhar
# Roll No.  : RU-25-11057 (ERP ID)
# Unit      : Unit 3 - Object-Oriented Programming in Python
# Question  : 3.1 - Multi-Account Banking Application
"""
BankAccount class demonstrating encapsulation (private __balance, protected
_account_number), class variables, @classmethod, @staticmethod, overdraft
protection, transfers between objects, and an interactive CLI menu.
"""

from datetime import datetime


class BankAccount:
    # ---- class variables (shared by all accounts)
    total_accounts = 0
    interest_rate = 4.0            # annual interest rate in %
    MIN_BALANCE = 100.0            # overdraft protection: balance can never fall below this

    def __init__(self, account_number, holder_name, opening_balance):
        if not BankAccount.is_valid_account_number(account_number):
            raise ValueError("Account number must be exactly 10 digits.")
        if not holder_name.strip():
            raise ValueError("Holder name cannot be empty.")
        if opening_balance < BankAccount.MIN_BALANCE:
            raise ValueError(f"Opening balance must be at least Rs. {BankAccount.MIN_BALANCE:,.2f}.")
        self._account_number = account_number          # protected attribute
        self.holder_name = holder_name.strip().title()
        self.__balance = float(opening_balance)        # private attribute (name-mangled)
        self.__history = []                            # transaction history list
        BankAccount.total_accounts += 1
        self.__record("OPEN", opening_balance, "Account opened")

    # ---- read-only access to protected / private data
    @property
    def account_number(self):
        return self._account_number

    @property
    def balance(self):
        return self.__balance

    # ---- internal helper
    def __record(self, kind, amount, note=""):
        self.__history.append({
            "time": datetime.now().strftime("%d-%b-%Y %H:%M:%S"),
            "type": kind, "amount": amount, "balance": self.__balance, "note": note})

    # ---- core operations
    def deposit(self, amount, kind="DEPOSIT", note=""):
        if amount <= 0:
            raise ValueError("Deposit amount must be greater than zero.")
        self.__balance += amount
        self.__record(kind, amount, note)

    def withdraw(self, amount, kind="WITHDRAW", note=""):
        if amount <= 0:
            raise ValueError("Withdrawal amount must be greater than zero.")
        if self.__balance - amount < BankAccount.MIN_BALANCE:      # overdraft protection
            raise ValueError(
                f"Overdraft protection: insufficient funds. Maximum withdrawable amount is "
                f"Rs. {max(self.__balance - BankAccount.MIN_BALANCE, 0):,.2f}.")
        self.__balance -= amount
        self.__record(kind, amount, note)

    def transfer(self, target, amount):
        if not isinstance(target, BankAccount):
            raise TypeError("Transfer target must be a BankAccount.")
        if target is self:
            raise ValueError("Cannot transfer to the same account.")
        self.withdraw(amount, "TRANSFER-OUT", f"To {target.account_number}")
        target.deposit(amount, "TRANSFER-IN", f"From {self.account_number}")

    def apply_monthly_interest(self):
        interest = round(self.__balance * BankAccount.interest_rate / 100 / 12, 2)
        if interest > 0:
            self.deposit(interest, "INTEREST", f"Monthly interest @ {BankAccount.interest_rate}% p.a.")
        return interest

    def print_statement(self):
        print(f"\n  Statement for {self.holder_name} (A/C {self._account_number})")
        print(f"  {'Date & Time':<22}{'Type':<14}{'Amount':>12}{'Balance':>14}  Note")
        print("  " + "-" * 80)
        for t in self.__history:
            print(f"  {t['time']:<22}{t['type']:<14}{t['amount']:>12,.2f}{t['balance']:>14,.2f}  {t['note']}")

    # ---- class & static methods
    @classmethod
    def set_interest_rate(cls, new_rate):
        if not 0 <= new_rate <= 20:
            raise ValueError("Interest rate must be between 0% and 20%.")
        cls.interest_rate = new_rate

    @staticmethod
    def is_valid_account_number(number):
        return isinstance(number, str) and number.isdigit() and len(number) == 10

    def __str__(self):
        return (f"A/C {self._account_number} | {self.holder_name:<20} | "
                f"Balance: Rs. {self.__balance:>12,.2f}")


# ====================================================================== CLI
accounts = {}


def read_amount(prompt):
    raw = input(prompt).strip()
    try:
        return float(raw)
    except ValueError:
        raise ValueError(f"'{raw}' is not a valid amount.")


def get_account(prompt):
    number = input(prompt).strip()
    if number not in accounts:
        raise KeyError(f"No account found with number {number}.")
    return accounts[number]


def create_account():
    number = input("  Enter new 10-digit account number: ").strip()
    if number in accounts:
        raise ValueError("An account with this number already exists.")
    name = input("  Account holder name: ")
    opening = read_amount("  Opening balance (min Rs. 100): ")
    accounts[number] = BankAccount(number, name, opening)
    print("  Account created successfully!")


def do_deposit():
    acc = get_account("  Account number: ")
    acc.deposit(read_amount("  Amount to deposit: "))
    print(f"  Deposited. New balance: Rs. {acc.balance:,.2f}")


def do_withdraw():
    acc = get_account("  Account number: ")
    acc.withdraw(read_amount("  Amount to withdraw: "))
    print(f"  Withdrawn. New balance: Rs. {acc.balance:,.2f}")


def do_transfer():
    src = get_account("  From account number: ")
    dst = get_account("  To account number  : ")
    amount = read_amount("  Amount to transfer: ")
    src.transfer(dst, amount)
    print(f"  Transferred Rs. {amount:,.2f}. Balances -> {src.holder_name}: "
          f"Rs. {src.balance:,.2f} | {dst.holder_name}: Rs. {dst.balance:,.2f}")


def do_balance():
    print("  " + str(get_account("  Account number: ")))


def do_statement():
    get_account("  Account number: ").print_statement()


def do_interest():
    acc = get_account("  Account number: ")
    print(f"  Interest credited: Rs. {acc.apply_monthly_interest():,.2f}  |  New balance: Rs. {acc.balance:,.2f}")


def do_rate():
    print(f"  Current interest rate: {BankAccount.interest_rate}% p.a.")
    BankAccount.set_interest_rate(read_amount("  New interest rate (%): "))
    print(f"  Interest rate updated to {BankAccount.interest_rate}% for ALL accounts.")


def do_list():
    if not accounts:
        print("  No accounts yet.")
        return
    for acc in accounts.values():
        print("  " + str(acc))
    print(f"  Total accounts: {BankAccount.total_accounts} | Interest rate: {BankAccount.interest_rate}%")


MENU = """
------------------------------------------------
          MULTI-ACCOUNT BANKING SYSTEM
------------------------------------------------
  1. Create account        6. Interest credit
  2. Deposit               7. Change interest rate
  3. Withdraw              8. List all accounts
  4. Transfer              9. Mini statement
  5. Check balance         0. Exit
------------------------------------------------"""

ACTIONS = {"1": create_account, "2": do_deposit, "3": do_withdraw, "4": do_transfer,
           "5": do_balance, "6": do_interest, "7": do_rate, "8": do_list, "9": do_statement}


def main():
    while True:
        print(MENU)
        choice = input("Enter choice: ").strip()
        if choice == "0":
            print("Thank you for banking with us. Goodbye!")
            break
        action = ACTIONS.get(choice)
        if action is None:
            print("  Invalid choice.")
            continue
        try:
            action()
        except (ValueError, TypeError) as err:
            print(f"  Error: {err}")
        except KeyError as err:
            print(f"  Error: {err.args[0]}")


if __name__ == "__main__":
    try:
        main()
    except (EOFError, KeyboardInterrupt):
        print("\nProgram terminated.")

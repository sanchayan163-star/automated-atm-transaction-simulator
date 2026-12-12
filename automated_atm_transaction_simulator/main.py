"""
Automated ATM Transaction Simulator
A beginner-friendly console application demonstrating while loops,
nested if-else conditionals, input validation, and break statements.
"""

from decimal import Decimal, InvalidOperation

INITIAL_BALANCE = Decimal("1000.00")


def read_amount(prompt: str) -> Decimal | None:
    """Read a positive monetary amount. Return None for invalid input."""
    raw_value = input(prompt).strip()

    try:
        amount = Decimal(raw_value)
    except InvalidOperation:
        print("Invalid amount. Please enter a number (for example, 250 or 250.50).")
        return None

    if not amount.is_finite():
        print("Invalid amount. Please enter a finite number.")
        return None

    if amount <= 0:
        print("Amount must be greater than zero.")
        return None

    # This simple simulator accepts up to two decimal places.
    if amount != amount.quantize(Decimal("0.01")):
        print("Please enter an amount with no more than two decimal places.")
        return None

    return amount


def display_menu() -> None:
    """Display the ATM menu."""
    print("\n========== ATM MENU ==========")
    print("1. Withdraw money")
    print("2. Deposit money")
    print("3. Check balance")
    print("4. Exit")
    print("==============================")


def withdraw(balance: Decimal) -> Decimal:
    """Withdraw money if the amount is valid and funds are sufficient."""
    amount = read_amount("Enter amount to withdraw: ")
    if amount is None:
        return balance

    # Nested if-else checks whether the account has enough money.
    if amount <= balance:
        balance -= amount
        print(f"Withdrawal successful. Please collect your cash.")
        print(f"Remaining balance: ₹{balance:.2f}")
    else:
        print("Insufficient balance. Transaction cancelled.")

    return balance


def deposit(balance: Decimal) -> Decimal:
    """Deposit a valid amount into the account."""
    amount = read_amount("Enter amount to deposit: ")
    if amount is None:
        return balance

    if amount > 0:
        balance += amount
        print("Deposit successful.")
        print(f"Updated balance: ₹{balance:.2f}")
    else:
        # Defensive branch; read_amount already rejects zero/negative values.
        print("Deposit amount must be greater than zero.")

    return balance


def run_atm(initial_balance: Decimal = INITIAL_BALANCE) -> None:
    """Run the ATM until the user chooses Exit."""
    balance = initial_balance

    print("Welcome to the Automated ATM Transaction Simulator!")
    print(f"Available starting balance: ₹{balance:.2f}")

    # The while loop keeps showing the menu until the user exits.
    while True:
        display_menu()
        choice = input("Choose an option (1-4): ").strip()

        # Nested if-else conditionals process the selected menu option.
        if choice == "1":
            balance = withdraw(balance)
        else:
            if choice == "2":
                balance = deposit(balance)
            else:
                if choice == "3":
                    print(f"Your current balance is: ₹{balance:.2f}")
                else:
                    if choice == "4":
                        print("Thank you for using the ATM. Goodbye!")
                        break
                    else:
                        print("Invalid choice. Please select 1, 2, 3, or 4.")


if __name__ == "__main__":
    run_atm()

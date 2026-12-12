# Automated ATM Transaction Simulator

A beginner-friendly Python console project that simulates the basic options available at an ATM.

## Features

- Withdraw money
- Deposit money
- Check the current account balance
- Keep showing the menu until the user chooses Exit
- Handle invalid menu choices and invalid amounts
- Prevent withdrawals that exceed the available balance
- Use `Decimal` for accurate money calculations

> **Note:** This is an educational simulation. It does not connect to a bank, use a real account, or process real money.

## Requirements

- Python 3.10 or later
- No external packages are required

## Project structure

```text
automated_atm_transaction_simulator/
├── main.py
├── README.md
├── .gitignore
└── tests/
    └── test_atm.py
```

## How to run

1. Install Python 3.10 or later.
2. Download or clone this project.
3. Open a terminal in the project folder.
4. Run:

   ```bash
   python main.py
   ```

The simulator starts with a sample balance of **₹1,000.00**. You can change this value by editing `INITIAL_BALANCE` near the top of `main.py`.

## Menu options

| Option | Action |
|---|---|
| 1 | Withdraw money |
| 2 | Deposit money |
| 3 | Check balance |
| 4 | Exit the simulator |

## Example run

```text
Welcome to the Automated ATM Transaction Simulator!
Available starting balance: ₹1000.00

========== ATM MENU ==========
1. Withdraw money
2. Deposit money
3. Check balance
4. Exit
==============================
Choose an option (1-4): 2
Enter amount to deposit: 500
Deposit successful.
Updated balance: ₹1500.00
```

Your actual interaction will continue until you select option `4`.

## Concepts demonstrated

- `while True` creates a continuous menu.
- `if-else` and nested `if-else` statements select and process operations.
- `break` stops the loop when the user chooses Exit.
- Functions keep the code organized and reusable.
- Input validation handles incorrect entries.
- `Decimal` helps avoid common floating-point rounding problems in money calculations.

## Run the tests

The project includes basic automated tests using Python's built-in `unittest` module:

```bash
python -m unittest discover -s tests -v
```

## Upload this project to GitHub

1. Sign in to GitHub and create a **New repository**.
2. Give it a name such as `automated-atm-transaction-simulator`.
3. Do not add a README on GitHub if you are uploading this project's existing README.
4. Extract the downloaded ZIP file.
5. Open a terminal inside the extracted project folder and run:

   ```bash
   git init
   git add .
   git commit -m "Add automated ATM transaction simulator"
   git branch -M main
   git remote add origin https://github.com/YOUR-USERNAME/automated-atm-transaction-simulator.git
   git push -u origin main
   ```

6. Replace `YOUR-USERNAME` with your GitHub username.

If Git asks you to authenticate, follow GitHub's sign-in prompt. Never put your GitHub password or personal access token inside the source code.

## License

This project is provided for educational use. You may adapt it for learning and coursework.

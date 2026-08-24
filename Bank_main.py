# -------------------------------
# Smart Banking System
# A simple command-line banking application
# demonstrating Object-Oriented Programming (OOP).
# -------------------------------

class Customer:
    # Initialize a new customer with their account details
    def __init__(self, name, account_number, pin, balance=0):
        self.name = name
        self.account_number = account_number
        self.pin = pin
        self.balance = balance

    # Deposit money into the customer's account
    def deposit(self, amount):
        if amount > 0:
            self.balance += amount
            return f"Deposited {amount}. New balance is {self.balance}."
        else:
            return "Deposit amount must be positive."

    # Withdraw money if sufficient funds are available
    def withdraw(self, amount):
        if 0 < amount <= self.balance:
            self.balance -= amount
            return f"Withdrew {amount}. New balance is {self.balance}."
        else:
            return "Insufficient funds or invalid withdrawal amount."

    # Calculate interest for a savings account
    def savings_account(self):
        interest_rate = 0.02  # 2% interest rate
        interest = self.balance * interest_rate
        return f"Current interest rate is {interest_rate * 100}%. Interest earned: {interest}. Total balance with interest: {self.balance + interest}."

    # Return the current account balance
    def get_balance(self):
        return f"Current balance is {self.balance}."


# Search for a customer by account number.
# If a PIN is provided, verify it as well.
def find_customer(account_number, pin=None):
    for customer in customers:
        if customer.account_number == account_number and (
            pin is None or customer.pin == pin
        ):
            return customer
    return None


# Store all customer objects in memory
customers = []


# Main program loop
while True:

    # Display the main menu
    print("\nWelcome to Smart Banking")
    print("1. Create Account")
    print("2. Login to Account")
    print("3. Check Balance")
    print("4. Exit")

    choice = input("\nEnter your choice: ")

    # -------------------------------
    # Create a new bank account
    # -------------------------------
    if choice == '1':

        name = input("\nEnter your name: ")
        account_number = input("Enter your account number: ")
        pin = input("Set your PIN: ")

        # Prevent duplicate account numbers
        if find_customer(account_number):
            print("Account number already exists.")

        else:
            customer = Customer(name, account_number, pin)
            customers.append(customer)

            print(f"\nAccount created for {name} with account number {account_number}.")

    # -------------------------------
    # Login to an existing account
    # -------------------------------
    elif choice == '2':

        account_number = input("\nEnter your account number: ")
        pin = input("Enter your PIN: ")

        # Authenticate customer
        customer = find_customer(account_number, pin)

        if customer:

            print(f"\nWelcome back, {customer.name}!")
            print("1. Current Account")
            print("2. Savings Account")

            account_choice = input("\nSelect account type: ")

            # Current account operations
            if account_choice == '1':

                print("\nCurrent account selected.")
                print("1. Deposit")
                print("2. Withdraw")

                sub_choice = input("\nEnter your choice: ")

                # Deposit money
                if sub_choice == '1':
                    try:
                        amount = float(input("\nEnter amount to deposit: "))
                        print(customer.deposit(amount))
                    except ValueError:
                        print("Please enter a valid number.")

                # Withdraw money
                elif sub_choice == '2':
                    try:
                        amount = float(input("\nEnter amount to withdraw: "))
                        print(customer.withdraw(amount))
                    except ValueError:
                        print("Please enter a valid number.")

                else:
                    print("\nInvalid choice.")

            # Savings account option
            elif account_choice == '2':
                print("\nSavings account selected.")
                print("Calculating interest...")
                print(customer.savings_account())

            else:
                print("\nInvalid account type selected.")

        else:
            print("\nInvalid account number or PIN.")

    # -------------------------------
    # Check account balance
    # -------------------------------
    elif choice == '3':

        account_number = input("\nEnter your account number: ")
        pin = input("Enter your PIN: ")

        customer = find_customer(account_number, pin)

        if customer:
            print(customer.get_balance())
        else:
            print("\nInvalid account number or PIN.")

    # -------------------------------
    # Exit the application
    # -------------------------------
    elif choice == '4':
        print("\nExiting Smart Banking. Thank you for using our services!")
        break
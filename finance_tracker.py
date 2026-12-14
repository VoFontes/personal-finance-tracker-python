import csv
from datetime import datetime


def load_transactions(filename):
    """Load transactions from a CSV file."""
    transactions = []

    try:
        with open(filename, "r") as file:
            reader = csv.DictReader(file)

            for row in reader:
                transactions.append(row)

    except FileNotFoundError:
        pass

    return transactions


def save_transaction(filename, transaction):
    """Save one transaction to the CSV file."""
    file_exists = False

    try:
        with open(filename, "r"):
            file_exists = True
    except FileNotFoundError:
        pass

    with open(filename, "a", newline="") as file:
        fieldnames = ["date", "type", "category", "description", "amount"]
        writer = csv.DictWriter(file, fieldnames=fieldnames)

        if not file_exists:
            writer.writeheader()

        writer.writerow(transaction)


def add_income(category, description, amount):
    """Create an income transaction."""
    return {
        "date": datetime.now().strftime("%Y-%m-%d"),
        "type": "income",
        "category": category,
        "description": description,
        "amount": str(amount)
    }


def add_expense(category, description, amount):
    """Create an expense transaction."""
    return {
        "date": datetime.now().strftime("%Y-%m-%d"),
        "type": "expense",
        "category": category,
        "description": description,
        "amount": str(amount)
    }


def calculate_total_income(transactions):
    """Calculate the total income."""
    total = 0

    for transaction in transactions:
        if transaction["type"] == "income":
            total += float(transaction["amount"])

    return total


def calculate_total_expenses(transactions):
    """Calculate the total expenses."""
    total = 0

    for transaction in transactions:
        if transaction["type"] == "expense":
            total += float(transaction["amount"])

    return total


def calculate_balance(transactions):
    """Calculate the current balance."""
    income = calculate_total_income(transactions)
    expenses = calculate_total_expenses(transactions)

    return income - expenses


def expenses_by_category(transactions):
    """Calculate total expenses for each category."""
    categories = {}

    for transaction in transactions:
        if transaction["type"] == "expense":
            category = transaction["category"]
            amount = float(transaction["amount"])

            if category in categories:
                categories[category] += amount
            else:
                categories[category] = amount

    return categories


def generate_report(transactions):
    """Generate a financial summary report."""
    income = calculate_total_income(transactions)
    expenses = calculate_total_expenses(transactions)
    balance = calculate_balance(transactions)
    categories = expenses_by_category(transactions)

    print("\n===== PERSONAL FINANCE REPORT =====")
    print(f"Total income:   ${income:.2f}")
    print(f"Total expenses: ${expenses:.2f}")
    print(f"Balance:        ${balance:.2f}")

    print("\nExpenses by category:")

    if categories:
        for category, amount in categories.items():
            print(f"{category}: ${amount:.2f}")
    else:
        print("No expenses recorded.")

    print("===================================")

    
def delete_transaction(filename):
    """Delete a transaction from the CSV file."""
    transactions = load_transactions(filename)

    if not transactions:
        print("No transactions available to delete.")
        return

    print("\n===== TRANSACTIONS =====")

    for index, transaction in enumerate(transactions, start=1):
        print(
            f"{index}. {transaction['date']} | "
            f"{transaction['type']} | "
            f"{transaction['category']} | "
            f"{transaction['description']} | "
            f"${float(transaction['amount']):.2f}"
        )

    try:
        choice = int(input("\nEnter the transaction number to delete: "))

        if choice < 1 or choice > len(transactions):
            print("Invalid transaction number.")
            return

        transaction = transactions[choice - 1]

        print(
            f"\nSelected: {transaction['description']} "
            f"(${float(transaction['amount']):.2f})"
        )

        confirmation = input("Are you sure you want to delete it? (y/n): ")

        if confirmation.lower() == "y":
            transactions.pop(choice - 1)

            with open(filename, "w", newline="") as file:
                fieldnames = ["date", "type", "category", "description", "amount"]
                writer = csv.DictWriter(file, fieldnames=fieldnames)

                writer.writeheader()
                writer.writerows(transactions)

            print("Transaction deleted successfully.")

        else:
            print("Deletion cancelled.")

    except ValueError:
        print("Please enter a valid number.")


def get_valid_amount():
    """Ask the user for a valid positive amount."""
    while True:
        try:
            amount = float(input("Amount: "))

            if amount > 0:
                return amount

            print("Amount must be greater than zero.")

        except ValueError:
            print("Invalid amount. Please enter a number.")

def main():
    """Run the Personal Finance Tracker."""
    filename = "transactions.csv"

    while True:
        print("\n===== PERSONAL FINANCE TRACKER =====")
        print("1. Add income")
        print("2. Add expense")
        print("3. View financial report")
        print("4. Delete transaction")
        print("5. Exit")

        choice = input("Choose an option: ")

        if choice == "1":
            category = input("Income category: ")
            description = input("Description: ")
            amount = get_valid_amount()

            transaction = add_income(category, description, amount)
            save_transaction(filename, transaction)

            print("Income added successfully.")

        elif choice == "2":
            category = input("Expense category: ")
            description = input("Description: ")
            amount = get_valid_amount()
            
            transaction = add_expense(category, description, amount)
            save_transaction(filename, transaction)

            print("Expense added successfully.")

        elif choice == "3":
            transactions = load_transactions(filename)
            generate_report(transactions)

        elif choice == "4":
            delete_transaction(filename)

        elif choice == "5":
            print("Thank you for using Personal Finance Tracker.")
            break

        else:
            print("Invalid option. Please try again.")


if __name__ == "__main__":
    main()
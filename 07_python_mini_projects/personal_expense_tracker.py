
# Project 8: Personal Expense Tracker

# Store all expenses
expenses = []


# Function to add an expense
def add_expense():

    category = input("Enter expense category: ")

    description = input("Enter expense description: ")

    try:
        amount = float(input("Enter expense amount: "))

        if amount <= 0:
            print("Expense amount must be greater than zero.")
            return

        # Store expense details in a dictionary
        expense = {
            "category": category,
            "description": description,
            "amount": amount
        }

        expenses.append(expense)

        print("Expense added successfully!")

    except ValueError:
        print("Invalid amount! Please enter a number.")


# Function to view all expenses
def view_expenses():

    if len(expenses) == 0:
        print("No expenses recorded.")
        return

    print("\n========== ALL EXPENSES ==========")

    for index, expense in enumerate(expenses, start=1):

        print("\nExpense Number:", index)
        print("Category:", expense["category"])
        print("Description:", expense["description"])
        print("Amount: ₹", expense["amount"])


# Function to calculate total expenses
def total_expenses():

    if len(expenses) == 0:
        print("No expenses available.")
        return

    total = 0

    for expense in expenses:
        total += expense["amount"]

    print("\nTotal Expenses: ₹", round(total, 2))


# Function to find the highest expense
def highest_expense():

    if len(expenses) == 0:
        print("No expenses available.")
        return

    highest = max(expenses, key=lambda expense: expense["amount"])

    print("\n========== HIGHEST EXPENSE ==========")
    print("Category:", highest["category"])
    print("Description:", highest["description"])
    print("Amount: ₹", highest["amount"])


# Function to show expenses category-wise
def category_summary():

    if len(expenses) == 0:
        print("No expenses available.")
        return

    summary = {}

    for expense in expenses:

        category = expense["category"]
        amount = expense["amount"]

        if category in summary:
            summary[category] += amount

        else:
            summary[category] = amount

    print("\n========== CATEGORY SUMMARY ==========")

    for category, amount in summary.items():

        print(category, ": ₹", round(amount, 2))


# Main program
while True:

    print("\n========== PERSONAL EXPENSE TRACKER ==========")

    print("1. Add Expense")
    print("2. View All Expenses")
    print("3. Calculate Total Expenses")
    print("4. Find Highest Expense")
    print("5. Category-wise Summary")
    print("6. Exit")

    choice = input("\nEnter your choice (1-6): ")

    if choice == "1":
        add_expense()

    elif choice == "2":
        view_expenses()

    elif choice == "3":
        total_expenses()

    elif choice == "4":
        highest_expense()

    elif choice == "5":
        category_summary()

    elif choice == "6":
        print("Thank you for using Personal Expense Tracker!")
        break

    else:
        print("Invalid choice! Please select between 1 and 6.")

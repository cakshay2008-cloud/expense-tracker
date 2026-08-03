expenses = []


def add_expense():
    date = input("Enter Date (DD-MM-YYYY): ")
    category = input("Enter Category: ")
    amount = float(input("Enter Amount: "))
    description = input("Enter Description: ")

    expense = {
        "date": date,
        "category": category,
        "amount": amount,
        "description": description
    }

    expenses.append(expense)
    print("\nExpense Added Successfully!\n")


def view_expenses():
    if not expenses:
        print("\nNo Expenses Found!\n")
        return

    print("\n------ Expense List ------")
    for i, expense in enumerate(expenses, start=1):
        print(f"\nExpense {i}")
        print(f"Date       : {expense['date']}")
        print(f"Category   : {expense['category']}")
        print(f"Amount     : ₹{expense['amount']}")
        print(f"Description: {expense['description']}")


def total_expense():
    total = 0
    for expense in expenses:
        total += expense["amount"]

    print(f"\nTotal Expense = ₹{total}\n")


while True:
    print("\n====== Expense Tracker ======")
    print("1. Add Expense")
    print("2. View Expenses")
    print("3. Total Expense")
    print("4. Exit")

    choice = input("Enter Your Choice: ")

    if choice == "1":
        add_expense()

    elif choice == "2":
        view_expenses()

    elif choice == "3":
        total_expense()

    elif choice == "4":
        print("Thank You!")
        break

    else:
        print("Invalid Choice!")
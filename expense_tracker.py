
expenses = []

while True:
    print("\n===== EXPENSE TRACKER =====")
    print("1. Add Expense")
    print("2. View Expenses")
    print("3. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        name = input("Enter expense name: ")
        amount = float(input("Enter amount: "))
        category = input("Enter category: ")

        expense = {
            "name": name,
            "amount": amount,
            "category": category
        }

        expenses.append(expense)

        print("Expense added successfully!")

    elif choice == "2":
        total = 0

        if len(expenses) == 0:
            print("No expenses recorded yet!")

        else:
            print("\n----- YOUR EXPENSES -----")

            for expense in expenses:
                print(
                    expense["name"],
                    "-",
                    expense["amount"],
                    "-",
                    expense["category"]
                )

                total += expense["amount"]

            print("-------------------------")
            print("Total Expenses:", total)

    elif choice == "3":
        print("Thank you for using Expense Tracker!")
        break

    else:
        print("Invalid choice!")

import csv

expenses = []
budget = 0


def load_expenses():

    try:
        with open("expenses.csv", "r") as file:
            reader = csv.DictReader(file)

            for row in reader:
                expense = {
                    "date": row["date"],
                    "category": row["category"],
                    "amount": float(row["amount"]),
                    "description": row["description"]
                }

                expenses.append(expense)

    except FileNotFoundError:
        print("No previous expense file found.")

    return expenses



def add_expense():
    date=input("Enter date of expance : ")
    category=input("Enter the category of the expense : ")
    try :
        amount=float(input("Amount spent : "))
    except Exception as e :
        print("ERROR : ",e)
    description=input("Enter description : ")
    expense = {
        "date": date,
        "category": category,
        "amount": amount,
        "description": description
    }
    expenses.append(expense)



def view_expense() :
    if len(expenses) == 0:
        print("No expenses found.")
        return

    for item in expenses:
        print("Date:", item["date"])
        print("Category:", item["category"])
        print("Amount:", item["amount"])
        print("Description:", item["description"])
        print("-" * 30)


def set_budget():
    global budget
    budget = float(input("Enter monthly budget: "))

def track_budget():

    if budget == 0:
        print("Please set a budget first.")
        return

    if len(expenses) == 0:
        print("No expenses recorded.")
        return

    total = 0

    for item in expenses:
        total += item["amount"]

    if total>budget :
        print("You have exceeded your budget!")
    else :
        remaining = budget - total   
        print(f"You have {remaining} left for the month")


def save_expenses():
    with open("expenses.csv", "w", newline="") as f:
        writer = csv.writer(f)

      
        writer.writerow(["date", "category", "amount", "description"])

        # Expense rows
        for item in expenses:
            writer.writerow([
                item["date"],
                item["category"],
                item["amount"],
                item["description"]
            ])

    print("Expenses saved successfully!")
     




def menu() :
    while True:
        print("\nExpense Tracker")
        print("1. Add Expense")
        print("2. View Expenses")
        print("3. Set Budget")
        print("4. Track Budget")
        print("5. Save Expenses")
        print("6. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            add_expense()

        elif choice == "2":
            view_expense()

        elif choice == "3":
            set_budget()

        elif choice == "4":
            track_budget()

        elif choice == "5":
            save_expenses()

        elif choice == "6":
            save_expenses()
            print("Goodbye!")
            break
        else :
            print("Invalid choice. Please enter a number between 1 and 6.")



expenses = load_expenses()
menu()
    




















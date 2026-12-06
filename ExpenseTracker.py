#Version 1+2
import json
import math

def add_expense(amount, category_exp, description_exp):
    data.append({"Amount" : amount, "Category" : category_exp, "Description" : description_exp})
    try:
        with open("newfile.json", "w") as f:
            f.write("[\n")
            f.write(",\n".join(json.dumps(item) for item in data))
            f.write("\n]")
    except OSError as e:
        data.pop()
        print(e)
        print("The data could not be saved due to an error.")
    else:
        print("\nData recorded successfully!")

def print_expense():
    if not data:
        print("No Expenses Available. Please add & then try again.")
        return
    print("\n")
    for items in data:
        print("Amount spent: ",items["Amount"])
        print("Expenditure Category: ",items["Category"])
        print("Expenditure Description: ",items["Description"])
        print("\n")

def total_spent():
    total = 0
    for instances in data:
        total += instances["Amount"]
    return total

try:
    with open("newfile.json", "r") as f:
        data = json.load(f)
except FileNotFoundError:
    data = []

while True:
    print("\n")
    print("--- Command-Line Expense Tracker ---")
    print("Choices:-")
    print("1. Add expense")
    print("2. View all expenses")
    print("3. View total spent")
    print("4. Exit")

    try:
        choice = int(input("\nEnter your choice: "))
    except ValueError:
        print("\nInvalid Choice! Please enter a valid choice.")
        continue
    if choice not in [1,2,3,4]:
        print("\nInvalid Choice! Please enter a valid choice.")
        continue

    if choice == 1:
        try:
            amt = float(input("\nEnter the amount: "))
        except ValueError:
            print("Invalid Amount Entered. Try Again.")
            continue
        if not math.isfinite(amt):
            print("Invalid Amount Entered. Try Again.")
            continue
        amt = round(amt, 2)
        if amt <= 0:
            print("Invalid Amount Entered. Try Again.")
            continue

        category = input("\nEnter the Category(for e.g. food, travel, bill, etc.): ").strip().lower()
        if not category:
            print("\nEmpty category is not accepted. Please add a category.")
            continue
        category = " ".join(category.split())

        description = input("\nEnter the appropriate description for your expense: ").strip()
        if not description:
            description = "No Description Entered"
        print("\n")
        add_expense(amt, category, description)

    elif choice == 2:
        print_expense()

    elif choice == 3:
        total_amt_spent = total_spent()
        print("\nTotal Expenditure:%.2f" % total_amt_spent)
        print("\n")

    elif choice == 4:
        with open("newfile.json", "w") as f:
            f.write("[\n")
            f.write(",\n".join(json.dumps(item) for item in data))
            f.write("\n]")
        break

print("\n")
print("Thank You for using the Expense Tracker. See you again <3")



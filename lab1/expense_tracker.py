<<<<<<< HEAD

=======
>>>>>>> 2d2dcb627c7ea37063431db0cccbaebef4c65709
expenses=[]
def add_expense():
    description=input("Enter expense description: ").strip()
    if not description:
        print("Description cannot be empty.")
        return
    while True:
        raw_amount=input("Enter amount: ").strip()
        try:
            amount=float(raw_amount)
        except ValueError:
            print("Invalid input. Please enter a numeric amount.")
            continue
        if amount<=0:
            print("Amount must be greater than 0.")
            continue
        expenses.append((description, amount))
        print(f"Added '{description}' - {amount:.2f}")
        break
def view_expenses():
    if not expenses:
        print("No expenses recorded yet.")
        return
    print("\nAll Expenses:\n")
    for index, (description, amount) in enumerate(expenses, start=1):
        print(f"{index}. {description}: {amount:.2f}")
def show_total():
    total=sum(amount for _, amount in expenses)
    print(f"\nTotal spent: {total:.2f}")
def show_menu():
    print("\n-----select menu----")
    print("1. Add expense")
    print("2. View all expenses")
    print("3. View total spent")
    print("4. Exit")
def main():
    while True:
        show_menu()
        choice=input("Enter your choice (1-4): ")
        if choice=="1":
            add_expense()
        elif choice=="2":
            view_expenses()
        elif choice=="3":
            show_total()
        elif choice=="4":
            print("Exiting expense tracker. Goodbye!")
            break
        else:
            print("Invalid choice. Please enter a number from 1 to 4.")
if __name__=="__main__":
<<<<<<< HEAD
    main()
=======
    main()
>>>>>>> 2d2dcb627c7ea37063431db0cccbaebef4c65709

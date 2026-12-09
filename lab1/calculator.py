<<<<<<< HEAD

=======
>>>>>>> 2d2dcb627c7ea37063431db0cccbaebef4c65709
class Calculator:
    def add(self, a, b):
        return a + b
    def subtract(self, a, b):
        return a - b
    def multiply(self, a, b):
        return a * b
    def divide(self, a, b):
        try:
            return a / b
        except ZeroDivisionError:
            print("Error: Cannot divide by zero.")
            return None
def get_number(number):
    while True:
        raw_value=input(number)
        try:
            return float(raw_value)
        except ValueError:
            print("Invalid number. Please enter a numeric value.")
def show_menu():
    print("\n===== CALCULATOR =====")
    print("1. Add (+)")
    print("2. Subtract (-)")
    print("3. Multiply (*)")
    print("4. Divide (/)")
    print("5. Exit")
def main():
    calc=Calculator()
    while True:
        show_menu()
        choice=input("Choose an operation (1-5): ")
        if choice=="5":
            print("Existing calculator. Goodbye!")
            break
        if choice not in {"1", "2", "3", "4"}:
            print("Invalid choice. Please select a number from 1 to 5.")
            continue
        num1=get_number("Enter first number: ")
        num2=get_number("Enter second number: ")
        if choice=="1":
            result=calc.add(num1, num2)
        elif choice=="2":
            result=calc.subtract(num1, num2)
        elif choice=="3":
            result=calc.multiply(num1, num2)
        elif choice=="4":
            result=calc.divide(num1, num2)
        if result is not None:
            print(f"Result: {result}")
if __name__ == "__main__":
<<<<<<< HEAD
    main()




=======
    main()
>>>>>>> 2d2dcb627c7ea37063431db0cccbaebef4c65709

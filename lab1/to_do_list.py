<<<<<<< HEAD

=======
>>>>>>> 2d2dcb627c7ea37063431db0cccbaebef4c65709
FILENAME="todos.txt"
def load_todos():
    try:
        with open(FILENAME, "r", encoding="utf-8") as file:
            return [line.rstrip("\n") for line in file if line.strip()]
    except FileNotFoundError:
        return []
    except OSError as error:
        print(f"Error reading '{FILENAME}': {error}")
        return []
def save_todos(todos):
    try:
        with open(FILENAME, "w", encoding="utf-8") as file:
            for item in todos:
                file.write(f"{item}\n")
    except OSError as error:
        print(f"Error saving to '{FILENAME}': {error}")
def add_todo(todos):
    item=input("Enter a to-do item: ").strip()
    if not item:
        print("To-do item cannot be empty.")
        return
    todos.append(item)
    save_todos(todos)
    print(f"Added '{item}' and saved to {FILENAME}.")
def view_todos():
    todos=load_todos()
    if not todos:
        print("No to-do items found.")
        return
    print("\n----- To-Do List -----")
    for index, item in enumerate(todos, start=1):
        print(f"{index}. {item}")
def show_menu():
    print("\n===== TO-DO LIST =====")
    print("1. Add to-do item")
    print("2. View all to-do items")
    print("3. Exit")
def main():
    todos=load_todos()
    while True:
        show_menu()
        choice=input("Enter your choice (1-3): ")
        if choice=="1":
            add_todo(todos)
        elif choice=="2":
            view_todos()
        elif choice=="3":
            print("Exiting To-Do List. Goodbye!")
            break
        else:
            print("Invalid choice. Please enter a number from 1 to 3.")
if __name__=="__main__":
    main()
<<<<<<< HEAD

=======
>>>>>>> 2d2dcb627c7ea37063431db0cccbaebef4c65709

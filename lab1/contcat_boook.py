
contacts=[]
def add_contact():
    name=input("Enter a name: ").strip()
    if name=="":
        print("Name cannot be empty")
        return
    for contact in contacts:
        if contact["name"].lower()==name.lower():
            print("User already exists")
            return
    while True:
        number=input("Enter the phone number: ").strip()
        if not number.isdigit() or len(number)!=10:
            print("Invalid phone number. Please enter a 10-digit number.")
            continue
        duplicate=False
        for contact in contacts:
            if contact["phone"]==number:
                print(f"Phone number {number} is already saved with the name {name}. Enter a different number.")
                duplicate = True
                break
        if not duplicate:
            break
    contact = {
        "name": name,
        "phone": number,
    }
    contacts.append(contact)
    print(f"Contact '{name}' added successfully.")
def display_contacts():
    if len(contacts) == 0:
        print("No contacts available.")
        return
    print("\n----- All Contacts -----")
    for index, contact in enumerate(contacts, start=1):
        print(f"{index}. Name: {contact['name']} | Phone: {contact['phone']}")
def search_contact():
    if len(contacts)==0:
        print("No contacts available to search.")
        return
    search_name=input("Enter the name to search: ").strip().lower()
    if search_name=="":
        print("Search name cannot be empty.")
        return
    found_contacts=[]
    for contact in contacts:
        if contact["name"].lower()==search_name:
            found_contacts.append(contact)
    if len(found_contacts)==0:
        print(f"No contact found with the name '{search_name}'.")
    else:
        print("\n----- Search Results -----")

        for contact in found_contacts:
            print(f"Name: {contact['name']}")
            print(f"Phone: {contact['phone']}")
def show_menu():
    print("\n===== CONTACT BOOK =====")
    print("1. Add contact")
    print("2. View all contacts")
    print("3. Search contact by name")
    print("4. Exit")
def main():
    while True:
        show_menu()
        choice = input("Enter your choice (1-4): ").strip()
        if choice == "1":
            add_contact()
        elif choice == "2":
            display_contacts()
        elif choice == "3":
            search_contact()
        elif choice == "4":
            print("Thank you for using the Contact Book. Goodbye!")
            break
        else:
            print("Invalid choice. Please enter a number from 1 to 4.")
main()

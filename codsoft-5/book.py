# Contact Book Program in Python

contacts = {}

def add_contact():
    name = input("Enter Name: ")
    phone = input("Enter Phone Number: ")
    email = input("Enter Email: ")
    address = input("Enter Address: ")
    
    contacts[name] = {
        "phone": phone,
        "email": email,
        "address": address
    }
    print(f"\n✅ Contact '{name}' added successfully!\n")

def view_contacts():
    if contacts:
        print("\n📖 Contact List:")
        for name, details in contacts.items():
            print(f"\nName: {name}")
            print(f"Phone: {details['phone']}")
            print(f"Email: {details['email']}")
            print(f"Address: {details['address']}")
    else:
        print("\n❌ No contacts found.\n")

def search_contact():
    search = input("\n🔍 Enter Name or Phone Number to search: ")
    found = False
    for name, details in contacts.items():
        if search.lower() in name.lower() or search in details["phone"]:
            print(f"\nFound Contact: {name}")
            print(f"Phone: {details['phone']}")
            print(f"Email: {details['email']}")
            print(f"Address: {details['address']}")
            found = True
    if not found:
        print("\n❌ Contact not found.\n")

def update_contact():
    name = input("\n✏️ Enter the name of the contact to update: ")
    if name in contacts:
        print("Leave field blank if you don't want to change it.")
        phone = input("New Phone (press enter to skip): ")
        email = input("New Email (press enter to skip): ")
        address = input("New Address (press enter to skip): ")
        
        if phone: contacts[name]["phone"] = phone
        if email: contacts[name]["email"] = email
        if address: contacts[name]["address"] = address
        
        print(f"\n✅ Contact '{name}' updated successfully!\n")
    else:
        print("\n❌ Contact not found.\n")

def delete_contact():
    name = input("\n🗑️ Enter the name of the contact to delete: ")
    if name in contacts:
        del contacts[name]
        print(f"\n✅ Contact '{name}' deleted successfully!\n")
    else:
        print("\n❌ Contact not found.\n")

def menu():
    while True:
        print("\n===== Contact Book =====")
        print("1. Add Contact")
        print("2. View Contacts")
        print("3. Search Contact")
        print("4. Update Contact")
        print("5. Delete Contact")
        print("6. Exit")
        
        choice = input("Choose an option (1-6): ")
        
        if choice == "1":
            add_contact()
        elif choice == "2":
            view_contacts()
        elif choice == "3":
            search_contact()
        elif choice == "4":
            update_contact()
        elif choice == "5":
            delete_contact()
        elif choice == "6":
            print("\n👋 Exiting Contact Book. Goodbye!")
            break
        else:
            print("\n⚠️ Invalid choice, please try again.")

# Run the program
menu()

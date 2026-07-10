def display_menu():
    print("""Contact Book Menu:
1. Add Contact
2. View Contact
3. Edit Contact
4. Delete Contact
5. List All Contacts
6. Exit""")
def add_contact(contact_book):
    name = input()
    if name in contact_book:
        print("Contact already exists!")
    else:
        phone = input()
        email = input()
        address = input()
        contact_book[name] = {
	        "phone": phone,
	        "email": email,
	        "address": address
        }
        print("Contact added successfully!") 
def view_contact(contact_book):
    contact = input()
    if contact not in contact_book:
        print("Contact not found!")
    else:
        data = contact_book[contact]
        print(f"Name: {contact}")
        print(f"Phone: {data['phone']}")
        print(f"Email: {data['email']}")
        print(f"Address: {data['address']}")
def edit_contact(contact_book):
    input_contact = input()
    if input_contact not in contact_book:
        print("Contact not found!")
    else:
        phone = input()
        email = input()
        address = input()
        contact_book[input_contact] = {
	        "phone": phone,
	        "email": email,
	        "address": address
        }
        print("Contact updated successfully!")
def delete_contact(contact_book):
    del_contact = input()
    if del_contact not in contact_book:
        print("Contact not found!")
    else:
        del contact_book[del_contact]
        print("Contact deleted successfully!")
def list_all_contacts(contact_book):
    if not contact_book:
        print("No contacts available.")
    else:
        for name, info in contact_book.items():
            print(f"Name: {name}")
            print(f"Phone: {info['phone']}")
            print(f"Email: {info['email']}")
            print(f"Address: {info['address']}")
            print()

contact_book = {}

while True:
    display_menu()
    choice = input()

    if choice == "1":
        add_contact(contact_book)
    elif choice == "2":
        view_contact(contact_book)
    elif choice == "3":
        edit_contact(contact_book)
    elif choice == "4":
        delete_contact(contact_book)
    elif choice == "5":
        list_all_contacts(contact_book)
    elif choice == "6":
        break
    else:
        print("Invalid choice. Please try again.")
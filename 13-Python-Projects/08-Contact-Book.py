
contacts = {}

def add_contact():
    name = input("Enter Name: ")
    phone = input("Enter Phone Number: ")

    if name and phone:
        contacts[name] = phone
        print("Contact Saved!")
    else:
        print("Name and phone are required!")

def view_contacts():
    if not contacts:
        print("No contacts available!")
    else:
        for name, phone in contacts.items():
            print(name, ":", phone)

def search_contact():
    name = input("Enter Name: ")

    if name in contacts:
        print("Phone Number:", contacts[name])
    else:
        print("Contact Not Found!")

def delete_contact():
    name = input("Enter Name: ")

    if name in contacts:
        del contacts[name]
        print("Contact Deleted!")
    else:
        print("Contact Not Found!")

while True:
    print("\n===== CONTACT BOOK =====")
    print("1. Add Contact")
    print("2. View Contacts")
    print("3. Search Contact")
    print("4. Delete Contact")
    print("5. Exit")

    choice = input("Choice: ")

    if choice == "1":
        add_contact()
    elif choice == "2":
        view_contacts()
    elif choice == "3":
        search_contact()
    elif choice == "4":
        delete_contact()
    elif choice == "5":
        break
    else:
        print("Invalid Choice!")

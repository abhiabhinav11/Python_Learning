
# Project 7: Contact Book

# Store all contacts in a dictionary
contacts = {}


# Function to add a contact
def add_contact():

    name = input("Enter contact name: ")

    phone = input("Enter phone number: ")

    if name == "" or phone == "":
        print("Name and phone number cannot be empty.")
        return

    contacts[name] = phone

    print("Contact added successfully!")


# Function to view all contacts
def view_contacts():

    if len(contacts) == 0:
        print("No contacts available.")
        return

    print("\n========== CONTACT LIST ==========")

    for name, phone in contacts.items():

        print("Name:", name)
        print("Phone:", phone)
        print("--------------------------------")


# Function to search for a contact
def search_contact():

    name = input("Enter name to search: ")

    if name in contacts:

        print("Contact Found!")
        print("Name:", name)
        print("Phone:", contacts[name])

    else:

        print("Contact not found!")


# Function to update a contact
def update_contact():

    name = input("Enter contact name to update: ")

    if name in contacts:

        new_phone = input("Enter new phone number: ")

        if new_phone == "":
            print("Phone number cannot be empty.")
            return

        contacts[name] = new_phone

        print("Contact updated successfully!")

    else:

        print("Contact not found!")


# Function to delete a contact
def delete_contact():

    name = input("Enter contact name to delete: ")

    if name in contacts:

        del contacts[name]

        print("Contact deleted successfully!")

    else:

        print("Contact not found!")


# Main program
while True:

    print("\n========== CONTACT BOOK ==========")

    print("1. Add Contact")
    print("2. View All Contacts")
    print("3. Search Contact")
    print("4. Update Contact")
    print("5. Delete Contact")
    print("6. Exit")

    choice = input("\nEnter your choice (1-6): ")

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

        print("Thank you for using Contact Book!")
        break

    else:

        print("Invalid choice! Please select between 1 and 6.")

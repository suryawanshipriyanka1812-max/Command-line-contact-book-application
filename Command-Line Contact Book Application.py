import os

def add_contact():
    name = input("Enter Name: ").strip()
    phone = input("Enter Phone Number: ").strip()
    email = input("Enter Email: ").strip()

    if not phone.isdigit():
        print("❌ Invalid phone number. Must contain only digits.\n")
        return
    if "@" not in email or "." not in email:
        print("❌ Invalid email format.\n")
        return

    if os.path.exists("contacts.txt"):
        with open("contacts.txt", "r") as f:
            for line in f:
                if name.lower() in line.lower() or phone in line or email.lower() in line.lower():
                    print("⚠️ Contact already exists.\n")
                    return

    with open("contacts.txt", "a") as f:
        f.write(f"{name},{phone},{email}\n")
    print("✅ Contact added successfully!\n")


def view_contacts():
    try:
        with open("contacts.txt", "r") as f:
            contacts = f.readlines()
            if not contacts:
                print("No contacts found.\n")
                return
            print("\n--- Contact List ---")
            print("{:<5} {:<15} {:<15} {:<25}".format("No", "Name", "Phone", "Email"))
            print("-" * 60)
            for i, contact in enumerate(contacts, start=1):
                try:
                    name, phone, email = contact.strip().split(",")
                    print("{:<5} {:<15} {:<15} {:<25}".format(i, name, phone, email))
                except ValueError:
                    continue
            print()
    except FileNotFoundError:
        print("No contacts found. Please add a contact first.\n")


def search_contact():
    search = input("Enter name or phone/email to search: ").lower()
    found = False
    try:
        with open("contacts.txt", "r") as f:
            for contact in f:
                if search in contact.lower():
                    try:
                        name, phone, email = contact.strip().split(",")
                        print(f"\nFound Contact → Name: {name}, Phone: {phone}, Email: {email}\n")
                        found = True
                    except ValueError:
                        continue
        if not found:
            print("❌ No matching contact found.\n")
    except FileNotFoundError:
        print("No contacts found. Please add a contact first.\n")


def update_contact():
    search = input("Enter name of the contact to update: ").lower()
    updated = False
    try:
        with open("contacts.txt", "r") as f:
            contacts = f.readlines()

        with open("contacts.txt", "w") as f:
            for contact in contacts:
                name, phone, email = contact.strip().split(",")
                if search == name.lower():
                    print(f"Editing Contact → Name: {name}, Phone: {phone}, Email: {email}")
                    new_name = input("Enter new Name (leave blank to keep same): ").strip() or name
                    new_phone = input("Enter new Phone (leave blank to keep same): ").strip() or phone
                    new_email = input("Enter new Email (leave blank to keep same): ").strip() or email
                    f.write(f"{new_name},{new_phone},{new_email}\n")
                    updated = True
                    print("✅ Contact updated successfully!\n")
                else:
                    f.write(contact)
        if not updated:
            print("❌ Contact not found.\n")
    except FileNotFoundError:
        print("No contacts found. Please add a contact first.\n")


def delete_contact():
    search = input("Enter name of the contact to delete: ").lower()
    deleted = False
    try:
        with open("contacts.txt", "r") as f:
            contacts = f.readlines()

        with open("contacts.txt", "w") as f:
            for contact in contacts:
                name, phone, email = contact.strip().split(",")
                if search == name.lower():
                    print(f"🗑️ Deleting Contact → Name: {name}, Phone: {phone}, Email: {email}")
                    deleted = True
                    continue
                f.write(contact)
        if deleted:
            print("✅ Contact deleted successfully!\n")
        else:
            print("❌ Contact not found.\n")
    except FileNotFoundError:
        print("No contacts found. Please add a contact first.\n")


def main():
    while True:
        print("===== Contact Book =====")
        print("1. Add Contact")
        print("2. View Contacts")
        print("3. Search Contact")
        print("4. Update Contact")
        print("5. Delete Contact")
        print("6. Exit")

        choice = input("Enter your choice: ")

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
            print("Exiting Contact Book. Thank you!")
            break
        else:
            print("Invalid choice, please try again.\n")


if __name__ == "__main__":
    main()

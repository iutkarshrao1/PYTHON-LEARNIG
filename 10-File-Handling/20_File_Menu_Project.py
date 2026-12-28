# File name
filename = "my_notes.txt"

# Display menu
while True:

    print("\n----- FILE HANDLING MENU -----")
    print("1. Write File")
    print("2. Read File")
    print("3. Append File")
    print("4. Delete File")
    print("5. Exit")

    choice = input("Enter your choice: ")

    # Write content
    if choice == "1":

        text = input("Enter content: ")

        with open(filename, "w") as file:
            file.write(text)

        print("Content saved successfully.")

    # Read content
    elif choice == "2":

        try:
            with open(filename, "r") as file:
                print("\nFile Content:")
                print(file.read())

        except FileNotFoundError:
            print("File does not exist.")

    # Append content
    elif choice == "3":

        text = input("Enter new content: ")

        with open(filename, "a") as file:
            file.write("\n" + text)

        print("Content added successfully.")

    # Delete file
    elif choice == "4":

        import os

        if os.path.exists(filename):
            os.remove(filename)
            print("File deleted successfully.")
        else:
            print("File does not exist.")

    # Exit program
    elif choice == "5":
        print("Program closed.")
        break

    else:
        print("Invalid choice.")
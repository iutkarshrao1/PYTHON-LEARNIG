# Create a list
fruits = ["Apple", "Banana", "Mango"]

# Take input from user
search = input("Enter fruit to search: ")

# Check whether fruit exists
if search in fruits:
    print("Fruit found.")
else:
    print("Fruit not found.")
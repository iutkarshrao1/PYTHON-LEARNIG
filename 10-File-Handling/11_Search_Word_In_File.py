# Open file
file = open("sample.txt", "r")

# Read file content
content = file.read()

# Take word from user
word = input("Enter word to search: ")

# Check whether word exists
if word.lower() in content.lower():
    print("Word found in file.")
else:
    print("Word not found.")

# Close file
file.close()
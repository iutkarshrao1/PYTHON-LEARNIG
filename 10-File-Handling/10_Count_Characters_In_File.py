# Open file
file = open("sample.txt", "r")

# Read complete content
content = file.read()

# Count characters including spaces
count = len(content)

# Display result
print("Total characters:", count)

# Close file
file.close()
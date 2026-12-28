# Open file
file = open("sample.txt", "r")

# Read complete content
content = file.read()

# Split content into words
words = content.split()

# Count words
count = len(words)

# Display result
print("Total words:", count)

# Close file
file.close()
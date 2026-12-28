# Open original file
source = open("sample.txt", "r")

# Read original content
content = source.read()

# Close original file
source.close()

# Create destination file
destination = open("copy.txt", "w")

# Write copied content
destination.write(content)

# Close destination file
destination.close()

print("File copied successfully.")
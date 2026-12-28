# Open file
file = open("sample.txt", "r")

# Read all lines
lines = file.readlines()

# Count lines
count = len(lines)

# Display result
print("Total lines:", count)

# Close file
file.close()
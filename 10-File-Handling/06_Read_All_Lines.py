# Open file
file = open("sample.txt", "r")

# Read all lines into a list
lines = file.readlines()

# Display each line
for line in lines:
    print(line.strip())

# Close file
file.close()
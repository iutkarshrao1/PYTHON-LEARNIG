# Open file in read mode
file = open("sample.txt", "r")

# Read file line by line
for line in file:
    print(line.strip())

# Close file
file.close()
# Try to open a file
try:

    # Open file in read mode
    file = open("sample.txt", "r")

    # Read content
    content = file.read()

    print(content)

    # Close file
    file.close()

# Handle missing file error
except FileNotFoundError:
    print("Error: File not found.")

# Handle other input/output errors
except OSError as error:
    print("File error:", error)
# Import operating system module
import os

# Check whether file exists
if os.path.exists("sample.txt"):

    # Rename the file
    os.rename("sample.txt", "new_sample.txt")

    print("File renamed successfully.")

else:
    print("File does not exist.")
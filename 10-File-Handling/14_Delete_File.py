# Import operating system module
import os

# Check whether file exists
if os.path.exists("new_sample.txt"):

    # Delete the file
    os.remove("new_sample.txt")

    print("File deleted successfully.")

else:
    print("File does not exist.")
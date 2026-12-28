# Import os module
import os

# Take file name from user
filename = input("Enter file name: ")

# Check file existence
if os.path.exists(filename):
    print("File exists.")
else:
    print("File does not exist.")
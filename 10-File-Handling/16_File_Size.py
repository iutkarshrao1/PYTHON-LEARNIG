# Import os module
import os

# File name
filename = "sample.txt"

# Check whether file exists
if os.path.exists(filename):

    # Get file size in bytes
    size = os.path.getsize(filename)

    # Display result
    print("File size:", size, "bytes")

else:
    print("File does not exist.")
    
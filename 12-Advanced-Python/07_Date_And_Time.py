# Working with date and time
from datetime import datetime

# Getting current date and time
now = datetime.now()

# Displaying formatted date and time
print("Date:", now.strftime("%d-%m-%Y"))
print("Time:", now.strftime("%H:%M:%S"))
print("Day:", now.strftime("%A"))
print("Month:", now.strftime("%B"))
# Working with JSON data
import json

# Creating Python dictionary
student = {
    "name": "Utkarsh",
    "course": "BCA",
    "marks": 85
}

# Converting dictionary into JSON string
json_data = json.dumps(student, indent=4)

print("JSON Data:")
print(json_data)

# Converting JSON string into dictionary
new_data = json.loads(json_data)

print("Student Name:", new_data["name"])
print("Course:", new_data["course"])
print("Marks:", new_data["marks"])
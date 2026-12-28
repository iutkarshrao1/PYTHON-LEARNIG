# Handling dictionary key error

student = {
    "name": "Utkarsh",
    "course": "BCA",
    "age": 19
}

try:
    key = input("Enter dictionary key: ")

    print("Value:", student[key])

except KeyError:
    print("Error: Key does not exist.")
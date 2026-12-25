# Program to calculate employee bonus

# Accept employee salary and experience
salary = float(input("Enter salary: "))
experience = int(input("Enter experience in years: "))

# Check input values
if salary < 0 or experience < 0:
    print("Invalid input")

# Calculate bonus based on experience
elif experience >= 10:
    bonus = salary * 0.20
    print("Bonus =", bonus)

elif experience >= 5:
    bonus = salary * 0.10
    print("Bonus =", bonus)

elif experience >= 2:
    bonus = salary * 0.05
    print("Bonus =", bonus)

else:
    print("No Bonus")
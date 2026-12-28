

salary = float(input("Enter employee salary: "))
experience = int(input("Enter years of experience: "))

if experience >= 5:
    bonus = salary * 0.10
else:
    bonus = salary * 0.05

total_salary = salary + bonus

print("\n--- Salary Details ---")
print("Basic Salary:", salary)
print("Bonus:", bonus)
print("Total Salary:", total_salary)

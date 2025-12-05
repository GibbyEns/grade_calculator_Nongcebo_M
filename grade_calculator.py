# grade_calculator.py

# Step 1: Get user input
name = input("Enter your name: ")

print("Enter your three subject marks:")
mark1 = float(input("Mark 1: "))
mark2 = float(input("Mark 2: "))
mark3 = float(input("Mark 3: "))

# Step 2: Calculate the average
average = (mark1 + mark2 + mark3) / 3

# Step 3: Determine the grade
if average >= 80:
    grade = "A"
elif average >= 70:
    grade = "B"
elif average >= 60:
    grade = "C"
elif average >= 50:
    grade = "D"
else:
    grade = "F"

# Step 4 (Bonus): Determine pass or fail
if average >= 50:
    result = "PASS"
else:
    result = "FAIL"

# Output the results
print("\n--- REPORT ---")
print(f"Student Name: {name}")
print(f"Average Mark: {average:.2f}")
print(f"Grade: {grade}")
print(f"Result: {result}")

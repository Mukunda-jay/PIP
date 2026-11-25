name = input("Enter student name: ")

mark1 = float(input("Enter first subject marks: "))
mark2 = float(input("Enter second subject marks: "))
mark3 = float(input("Enter third subject marks: "))

total = mark1 + mark2 + mark3
average = total / 3

print("\nStudent Name:", name)
print("Total Marks:", total)
print("Average Marks:", average)

if average >= 35:
    print("Result: Pass")
else:
    print("Result: Fail")
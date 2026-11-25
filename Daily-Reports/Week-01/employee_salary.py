def calculate_salary(basic_salary):
    hra = basic_salary * 0.20
    da = basic_salary * 0.10

    total_salary = basic_salary + hra + da

    return hra, da, total_salary


name = input("Enter employee name: ")
basic = float(input("Enter basic salary: "))

hra, da, total = calculate_salary(basic)

print("\n----- Employee Details -----")
print("Employee Name:", name)
print("Basic Salary:", basic)
print("HRA:", hra)
print("DA:", da)
print("Total Salary:", total)
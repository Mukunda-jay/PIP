
numbers = [10, 20, 30, 10, 40, 20, 50]

unique_numbers = []

for num in numbers:
    if num not in unique_numbers:
        unique_numbers.append(num)

print("Original List:", numbers)
print("List without duplicates:", unique_numbers)

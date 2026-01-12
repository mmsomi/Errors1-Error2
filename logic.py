# Program to calculate the average of numbers
# LOGICAL ERROR: It divides by a fixed number instead of the actual count

numbers = [10, 20, 30, 40]

# Wrong logic: dividing by 5 instead of len(numbers)
average = sum(numbers) / 5   # <-- Logical error here

print("Numbers:", numbers)
print("Calculated average:", average)
Numbers: [10, 20, 30, 40]
Calculated average: 20.0

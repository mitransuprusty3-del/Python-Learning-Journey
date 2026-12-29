import numpy as np

n = int(input("Enter number of elements: "))

numbers = []

for i in range(n):
    value = int(input(f"Enter number {i+1}: "))
    numbers.append(value)

arr = np.array(numbers)

print("NumPy Array:", arr)
print("Sum:", np.sum(arr))
print("Average:", np.mean(arr))
print("Maximum:", np.max(arr))
print("Minimum:", np.min(arr))
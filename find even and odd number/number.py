import numpy as np

arr = np.array([12, 15, 18, 21, 24, 27])

even = arr[arr % 2 == 0]
odd = arr[arr % 2 != 0]

print("Even numbers:", even)
print("Odd numbers:", odd)
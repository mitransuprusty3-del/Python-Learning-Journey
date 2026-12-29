import numpy as np

arr = np.array([0, 10, 20, 0, 30, 0, 40])

result = arr[arr != 0]


print("Original:", arr)
print("After removing zeros:", result)
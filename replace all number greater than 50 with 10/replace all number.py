import numpy as np

arr = np.array([10, 60, 30, 80, 40, 90])

arr[arr > 50] = 0

print(arr)
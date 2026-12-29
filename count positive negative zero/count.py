import numpy as np

arr = np.array([10, -5, 0, 20, -8, 0, 30])

print("Positive:", np.sum(arr > 0))

print("Negative:", np.sum(arr < 0))

print("Zero:", np.sum(arr == 0))
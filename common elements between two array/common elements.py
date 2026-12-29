import numpy as np

a = np.array([10, 20, 30, 40, 50])
b = np.array([30, 40, 50, 60, 70])

result = np.intersect1d(a, b)

print("Common elements:", result)
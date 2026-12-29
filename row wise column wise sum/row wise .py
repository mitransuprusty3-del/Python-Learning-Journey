import numpy as np

A = np.array([
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9]
])

print("Row sum:", np.sum(A, axis=1))
print("Column sum:", np.sum(A, axis=0))
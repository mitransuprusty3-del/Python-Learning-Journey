import numpy as np

arr = np.array([1, 2, 3, 2, 4, 5, 3, 6])

unique, counts = np.unique(arr, return_counts=True)

print("Duplicates:", unique[counts > 1])
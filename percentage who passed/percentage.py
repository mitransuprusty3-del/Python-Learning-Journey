import numpy as np

marks = np.array([78, 32, 65, 90, 25, 55])

passed = np.sum(marks >= 35)

percentage = (passed / len(marks)) * 100


print("Pass percentage:", percentage)
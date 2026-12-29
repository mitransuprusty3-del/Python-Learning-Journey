import numpy as np

arr = np.array([10, 20, 30, 40, 50])

position = np.where(arr == 30)


print("Position:", position[0])
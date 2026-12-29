import numpy as np

marks = np.array([45, 67, 89, 34, 90, 56])

avg = np.mean(marks)


print("Average:", avg)
print("Above Average:", marks[marks > avg])
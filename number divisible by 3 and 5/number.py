import numpy as np

arr = np.arange(1, 101)

result = arr[(arr % 3 == 0) & (arr % 5 == 0)]


print(result)
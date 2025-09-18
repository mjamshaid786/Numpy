import numpy as np

arr = np.arange(10, 100, 10)
print(arr)
print(arr[arr > 25])
print(arr[arr < 25])
print(arr[arr % 20 == 0])
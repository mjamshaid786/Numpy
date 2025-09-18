# Indexing in 1D array

import numpy as np

arr = np.array([10, 20, 30, 40, 50])
print(arr[2])

# Indexing in 2D array
arr_2d = np.array([[1, 2],
                   [4, 5],])

print(arr_2d[0,0]) # 1 ---> first row, first column
print(arr_2d[0,1]) # 2 ---> first row, second column
print(arr_2d[-1,-1]) # 5 ---> last column

import numpy as np

arr = np.array([[1, 2, 3],
                [4, 5, 6]])

# Checking the shape of array_matrix
print(arr.shape) # (2, 3) 2 Rows 3 Columns

# Checking dimensions of matrix
print(arr.ndim) # 2 Dimensions

# Checking total elements in array
print(arr.size) # 6

# Data Type
print(arr.dtype)

# Size of each element in bytes
print(arr.itemsize)

# Create an array of 20 random integers between 1 and 100.

import numpy as np

arr = np.random.randint(1, 100, 20) # (start, stop, size of matrix)
print(arr)
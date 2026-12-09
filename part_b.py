
import numpy as np

a = np.array([1, 2, 3, 4, 5])

# Example 1: Slicing creates a view
b = a[1:4]

b[0] = 99

print("After modifying view:")
print(a)

# Example 2: Fancy indexing creates a copy
c = a[[0, 2, 4]]

c[0] = -1

print("After modifying copy:")
print(a)

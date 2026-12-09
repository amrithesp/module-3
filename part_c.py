
import numpy as np

# Example 1
a = np.ones((3, 4))
b = np.ones((4,))

print("Example 1:")
print((a + b).shape)


# Example 2
a = np.ones((3, 4))
b = np.ones((3,))

print("\nExample 2:")
try:
    print((a + b).shape)
except ValueError as e:
    print("Broadcasting Error:", e)


# Example 3
a = np.ones((3, 1))
b = np.ones((1, 4))

print("\nExample 3:")
print((a + b).shape)


# Example 4
a = np.ones((2, 3))
b = np.ones((3, 2))

print("\nExample 4:")
try:
    print((a + b).shape)
except ValueError as e:
    print("Broadcasting Error:", e)


# Example 5
a = np.ones((5,))
b = np.ones((5, 1))

print("\nExample 5:")
print((a + b).shape)

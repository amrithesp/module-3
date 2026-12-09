
import numpy as np

from stats import (
    normalise,
    standardise,
    replace_outliers,
    top_k_indices,
    moving_average
)

# Test data
arr = np.array([10, 20, 30, 40, 50])

# 1. Normalisation
print("1. Normalise:")
print(normalise(arr))

# 2. Standardisation
print("\n2. Standardise:")
print(standardise(arr))

# 3. Replace Outliers
outlier_arr = np.array([10, 12, 11, 13, 100])
print("\n3. Replace Outliers:")
print(replace_outliers(outlier_arr, 1))

# 4. Top K Indices
top_arr = np.array([10, 50, 20, 80, 30])
print("\n4. Top K Indices:")
print(top_k_indices(top_arr, 2))

# 5. Moving Average
print("\n5. Moving Average:")
print(moving_average(arr, 3))

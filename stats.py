
import numpy as np


# 1. Normalise
def normalise(arr):
    arr = np.asarray(arr, dtype=float)

    min_value = np.min(arr)
    max_value = np.max(arr)

    if max_value == min_value:
        raise ValueError("Cannot normalise a constant array")

    return (arr - min_value) / (max_value - min_value)


# 2. Standardise
def standardise(arr):
    arr = np.asarray(arr, dtype=float)

    mean_value = np.mean(arr)
    std_value = np.std(arr)

    if std_value == 0:
        raise ValueError("Cannot standardise a constant array")

    return (arr - mean_value) / std_value


# 3. Replace outliers
def replace_outliers(arr, n):
    arr = np.asarray(arr, dtype=float)

    mean_value = np.mean(arr)
    std_value = np.std(arr)

    return np.where(
        np.abs(arr - mean_value) > n * std_value,
        mean_value,
        arr
    )


# 4. Top K indices
def top_k_indices(arr, k):
    arr = np.asarray(arr)

    if k < 0 or k > arr.size:
        raise ValueError("k must be between 0 and array size")

    return np.argsort(arr)[-k:][::-1]


# 5. Moving average
def moving_average(arr, w):
    arr = np.asarray(arr, dtype=float)

    if w <= 0 or w > arr.size:
        raise ValueError("Invalid window size")

    cumulative = np.cumsum(arr)

    cumulative = np.insert(cumulative, 0, 0)

    return (cumulative[w:] - cumulative[:-w]) / w

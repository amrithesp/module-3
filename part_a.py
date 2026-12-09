
import numpy as np
import time

# Create an array containing 1,000,000 random floats
arr = np.random.rand(1_000_000)

# Method 1: Plain Python for loop
start = time.perf_counter()

result1 = []
for num in arr:
    result1.append(num ** 2)

end = time.perf_counter()
time_loop = end - start


# Method 2: List comprehension
start = time.perf_counter()

result2 = [num ** 2 for num in arr]

end = time.perf_counter()
time_comprehension = end - start


# Method 3: NumPy vectorization
start = time.perf_counter()

result3 = arr ** 2

end = time.perf_counter()
time_vectorized = end - start


# Display execution times
print("----- Execution Times -----")
print(f"Python Loop:       {time_loop:.6f} seconds")
print(f"List Comprehension:{time_comprehension:.6f} seconds")
print(f"NumPy Vectorized:  {time_vectorized:.6f} seconds")


# Calculate speedup
print("\n----- Speedup -----")
print(f"Loop vs Vectorized: {time_loop / time_vectorized:.2f}x")
print(f"List vs Vectorized: {time_comprehension / time_vectorized:.2f}x")

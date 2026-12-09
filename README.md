# NumPy Vectorization and Statistics

## Project Overview
This project explores NumPy vectorization, array views and copies, broadcasting, and statistical operations.

## Part A - Vectorization Performance

Compared three methods for squaring 1,000,000 floating-point values.

| Method | Execution Time |
|---|---:|
| Python Loop | 0.118255 seconds |
| List Comprehension | 0.091468 seconds |
| NumPy Vectorization | 0.001729 seconds |

### Speedup
- Python Loop vs NumPy: 68.40x
- List Comprehension vs NumPy: 52.91x

### Why NumPy is faster
1. Compiled execution.
2. Reduced Python overhead.
3. Efficient memory handling.

## Part B - Views and Copies
- Slicing creates a view that shares memory with the original array.
- Fancy indexing creates an independent copy.

## Part C - Broadcasting

| Shapes | Result |
|---|---|
| (3,4) + (4,) | (3,4) |
| (3,4) + (3,) | Error |
| (3,1) + (1,4) | (3,4) |
| (2,3) + (3,2) | Error |
| (5,) + (5,1) | (5,5) |

## Part D - Statistical Functions

Implemented five functions in `stats.py`:
1. `normalise(arr)`
2. `standardise(arr)`
3. `replace_outliers(arr, n)`
4. `top_k_indices(arr, k)`
5. `moving_average(arr, w)`

All five functions use NumPy operations without Python loops.

## How to Run

Install NumPy:
```bash
py -m pip install numpy
```

Run the project:
```bash
py part_a.py
py part_b.py
py part_c.py
py part_d_test.py
```

## Technologies Used
- Python
- NumPy
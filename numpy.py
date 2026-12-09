# ============================================================
# NUMPY REVISION CHEAT SHEET
# Beginner to Intermediate
# ============================================================


# %%
# ============================================================
# 1. ENVIRONMENT SETUP & VERSION VERIFICATION
# ============================================================

# Installation via terminal:
# pip install numpy

import numpy as np

# Verify the installed NumPy version
print(np.__version__)


# %%
# ============================================================
# 2. PYTHON LIST VS NUMPY ARRAY (VECTORIZATION)
# ============================================================

# Native Python list: multiplication duplicates elements
my_list = [1, 2, 3, 4]
my_list = my_list * 2

print(my_list)
# Output: [1, 2, 3, 4, 1, 2, 3, 4]


# NumPy array: multiplication doubles each element
array = np.array([1, 2, 3, 4])
array = array * 2

print(array)
# Output: [2 4 6 8]

print(type(array))
# Output: <class 'numpy.ndarray'>

# Vectorization allows us to perform operations on entire
# arrays without explicitly writing Python for loops.


# %%
# ============================================================
# 3. MULTI-DIMENSIONAL ARRAYS, ATTRIBUTES & INDEXING
# ============================================================

# ------------------------------
# 3.1. Zero-dimensional array
# ------------------------------

# Scalar: a single value
arr_0d = np.array("A")

print(arr_0d)
print(arr_0d.ndim)  # 0
print(arr_0d.shape)  # ()


# ------------------------------
# 3.2. One-dimensional array
# ------------------------------

# Vector
arr_1d = np.array(["A", "B", "C"])

print(arr_1d)
print(arr_1d.ndim)  # 1
print(arr_1d.shape)  # (3,)


# ------------------------------
# 3.3. Two-dimensional array
# ------------------------------

# Matrix: rows and columns
arr_2d = np.array([["A", "B", "C"], ["D", "E", "F"], ["G", "H", "I"]])

print(arr_2d)
print(arr_2d.ndim)  # 2
print(arr_2d.shape)  # (3, 3)


# ------------------------------
# 3.4. Three-dimensional array
# ------------------------------

# Tensor: multiple layers of matrices
arr_3d = np.array(
    [
        [["A", "B", "C"], ["D", "E", "F"], ["G", "H", "I"]],
        [["J", "K", "L"], ["M", "N", "O"], ["P", "Q", "R"]],
        [["S", "T", "U"], ["V", "W", "X"], ["Y", "Z", " "]],
    ]
)

print(arr_3d)
print(arr_3d.ndim)  # 3
print(arr_3d.shape)  # (3, 3, 3)

# Shape: (layers, rows, columns)

# Important:
# Nested sequences must have consistent dimensions
# when creating a regular multidimensional NumPy array.


# ------------------------------
# 3.5. Multi-dimensional indexing
# ------------------------------

# Syntax: array[layer, row, column]

print(arr_3d[0, 0, 0])  # A
print(arr_3d[1, 1, 1])  # N
print(arr_3d[2, 0, 0])  # S

# Access an entire layer
print(arr_3d[0])

# Access a row within a layer
print(arr_3d[1, 0])

# Alternative indexing syntax
print(arr_3d[1][1][1])  # N


# ------------------------------
# 3.6. String concatenation
# ------------------------------

word = arr_3d[0, 0, 0] + arr_3d[2, 0, 0] + arr_3d[2, 0, 0]

print(word)  # ASS


# ------------------------------
# 3.7. Useful array attributes
# ------------------------------

print(arr_3d.ndim)  # Number of dimensions: 3
print(arr_3d.shape)  # Shape: (3, 3, 3)
print(arr_3d.size)  # Total elements: 27
print(arr_3d.dtype)  # Data type of elements


# %%
# ============================================================
# 4. ARRAY SLICING
# ============================================================

# Syntax: array[start:end:step]
# The ending index is always exclusive.

array = np.array([[1, 2, 3, 4], [5, 6, 7, 8], [9, 10, 11, 12], [13, 14, 15, 16]])


# ------------------------------
# 4.1. Row slicing
# ------------------------------

print(array[0])
# First row: [1 2 3 4]

print(array[-1])
# Last row: [13 14 15 16]

print(array[0:3])
# Rows at indices 0, 1, 2

print(array[1:])
# From row index 1 to the end

print(array[::2])
# Every second row

print(array[::-1])
# Reverse row order


# ------------------------------
# 4.2. Column slicing
# ------------------------------

# Syntax: array[row_slice, column_slice]

print(array[:, 0])
# First column: [1 5 9 13]

print(array[:, -1])
# Last column: [4 8 12 16]

print(array[:, 0:3])
# First three columns

print(array[:, ::2])
# Every second column

print(array[:, ::-1])
# Reverse column order


# ------------------------------
# 4.3. Sub-matrix quadrant slicing
# ------------------------------

# Top-left quadrant
print(array[0:2, 0:2])
# [[1 2]
#  [5 6]]

# Top-right quadrant
print(array[0:2, 2:])
# [[3 4]
#  [7 8]]

# Bottom-left quadrant
print(array[2:, 0:2])
# [[ 9 10]
#  [13 14]]

# Bottom-right quadrant
print(array[2:, 2:])
# [[11 12]
#  [15 16]]


# %%
# ============================================================
# 5. ARITHMETIC OPERATIONS & MATHEMATICS
# ============================================================

# ------------------------------
# 5.1. Scalar arithmetic
# ------------------------------

arr = np.array([1, 2, 3])

print(arr + 1)  # [2 3 4]
print(arr - 2)  # [-1 0 1]
print(arr * 3)  # [3 6 9]
print(arr / 4)  # [0.25 0.5 0.75]
print(arr**5)  # [1 32 243]


# ------------------------------
# 5.2. Vectorized math functions
# ------------------------------

print(np.sqrt(arr))
# Square root of each element

numbers = np.array([1.01, 2.5, 3.99])

print(np.round(numbers))
# [1. 2. 4.]
# NumPy rounds exact halfway values to the nearest even value.

print(np.floor(numbers))
# [1. 2. 3.] - Round down

print(np.ceil(numbers))
# [2. 3. 4.] - Round up

print(np.pi)
# 3.141592653589793


# ------------------------------
# 5.3. Circle area calculation
# ------------------------------

# Formula: Area = pi * radius^2

radii = np.array([1, 2, 3])

areas = np.pi * (radii**2)

print(areas)
# [3.14159265 12.56637061 28.27433388]


# ------------------------------
# 5.4. Element-wise arithmetic
# ------------------------------

arr1 = np.array([1, 2, 3])
arr2 = np.array([4, 5, 6])

print(arr1 + arr2)  # [5 7 9]
print(arr1 - arr2)  # [-3 -3 -3]
print(arr1 * arr2)  # [4 10 18]
print(arr1 / arr2)  # [0.25 0.4 0.5]
print(arr1**arr2)  # [1 32 729]

# Note:
# The * operator performs element-wise multiplication,
# not matrix multiplication.


# ------------------------------
# 5.5. Comparison operators
# ------------------------------

scores = np.array([91, 55, 100, 73, 42, 88])

print(scores == 100)
# [False False True False False False]

print(scores >= 60)
# [True False True True False True]

print(scores < 60)
# [False True False False True False]

print(scores != 100)
# [True True False True True True]


# ------------------------------
# 5.6. Conditional assignment
# ------------------------------

# Set all failing scores to zero

scores[scores < 60] = 0

print(scores)
# [91 0 100 73 0 88]


# %%
# ============================================================
# 6. BROADCASTING
# ============================================================

# Broadcasting allows NumPy to perform operations on arrays
# with different but compatible shapes.

# Broadcasting rules:
# Dimensions are compared from right to left.
# Two dimensions are compatible if:
# 1. They are equal, OR
# 2. One of them is 1.
# Missing leading dimensions are treated as 1.


# ------------------------------
# 6.1. Basic broadcasting
# ------------------------------

arr1 = np.array([[1, 2, 3, 4]])
# Shape: (1, 4)

arr2 = np.array([[1], [2], [3], [4]])
# Shape: (4, 1)

print(arr1.shape)  # (1, 4)
print(arr2.shape)  # (4, 1)

result = arr1 * arr2

print(result)
# [[ 1  2  3  4]
#  [ 2  4  6  8]
#  [ 3  6  9 12]
#  [ 4  8 12 16]]

print(result.shape)  # (4, 4)


# ------------------------------
# 6.2. Multiplication table
# ------------------------------

row_vec = np.array([[1, 2, 3, 4, 5, 6, 7, 8, 9, 10]])

col_vec = np.array([[1], [2], [3], [4], [5], [6], [7], [8], [9], [10]])

multiplication_table = row_vec * col_vec

print(multiplication_table)
print(multiplication_table.shape)  # (10, 10)


# %%
# ============================================================
# 7. AGGREGATE FUNCTIONS & AXIS SELECTION
# ============================================================

# Aggregate functions summarize data into single values
# or smaller arrays.

array = np.array([[1, 2, 3, 4, 5], [6, 7, 8, 9, 10]])


# ------------------------------
# 7.1. Global aggregations
# ------------------------------

print(np.sum(array))
# Sum: 55

print(np.mean(array))
# Average: 5.5

print(np.std(array))
# Standard deviation: 2.8722813232690143

print(np.var(array))
# Variance: 8.25

print(np.min(array))
# Minimum: 1

print(np.max(array))
# Maximum: 10

print(np.argmin(array))
# Flattened index of minimum value: 0

print(np.argmax(array))
# Flattened index of maximum value: 9


# ------------------------------
# 7.2. Axis selection
# ------------------------------

# For a 2D array:
# axis=0: reduce rows, producing one result per column.
# axis=1: reduce columns, producing one result per row.

print(np.sum(array, axis=0))
# Column sums: [7 9 11 13 15]

print(np.sum(array, axis=1))
# Row sums: [15 40]

print(np.mean(array, axis=0))
# Column averages: [3.5 4.5 5.5 6.5 7.5]

print(np.mean(array, axis=1))
# Row averages: [3. 8.]

print(np.max(array, axis=0))
# Column maximums: [6 7 8 9 10]

print(np.max(array, axis=1))
# Row maximums: [5 10]


# %%
# ============================================================
# 8. DATA FILTERING (BOOLEAN INDEXING & NP.WHERE)
# ============================================================

ages = np.array([[16, 17, 18, 19, 20, 21, 29, 65], [15, 18, 19, 20, 21, 22, 34, 70]])

print(ages.shape)  # (2, 8)


# ------------------------------
# 8.1. Boolean indexing
# ------------------------------

# Boolean indexing with an element-wise mask returns
# a one-dimensional array of matching elements.

under_18 = ages[ages < 18]
print(under_18)
# [16 17 15]

seniors = ages[ages >= 65]
print(seniors)
# [65 70]

evens = ages[ages % 2 == 0]
print(evens)
# [16 18 20 18 20 22 34 70]

odds = ages[ages % 2 != 0]
print(odds)
# [17 19 21 29 65 15 19 21]


# ------------------------------
# 8.2. Logical operators
# ------------------------------

# & = AND
# | = OR
# ~ = NOT

# Adults between 18 and 64
adults = ages[(ages >= 18) & (ages < 65)]

print(adults)

# People under 18 OR 65 and older
under18_or_senior = ages[(ages < 18) | (ages >= 65)]

print(under18_or_senior)
# [16 17 65 15 70]

# NOT operator
not_seniors = ages[~(ages >= 65)]

print(not_seniors)

# Important:
# Use & and | instead of Python's and/or
# for element-wise NumPy array conditions.
# Wrap each comparison in parentheses.


# ------------------------------
# 8.3. Preserving shape with np.where()
# ------------------------------

# Syntax:
# np.where(condition, value_if_true, value_if_false)

# Replace ages below 18 with zero
adults_preserved = np.where(ages >= 18, ages, 0)

print(adults_preserved)
# [[ 0  0 18 19 20 21 29 65]
#  [ 0 18 19 20 21 22 34 70]]

print(adults_preserved.shape)
# (2, 8)

# Replace values with labels
age_categories = np.where(ages >= 18, "Adult", "Minor")

print(age_categories)


# %%
# ============================================================
# 9. RANDOM NUMBER GENERATION, SHUFFLING & CHOICE
# ============================================================

# Initialize a random number generator
rng = np.random.default_rng()


# ------------------------------
# 9.1. Random integers
# ------------------------------

# The upper boundary is exclusive.

# Random integer between 1 and 6
single_dice = rng.integers(low=1, high=7)

print(single_dice)

# Generate three random integers
three_dice = rng.integers(low=1, high=7, size=3)

print(three_dice)

# Generate a random 2D array
matrix_rand = rng.integers(low=1, high=101, size=(3, 2))

print(matrix_rand)
# Shape: (3, 2)


# ------------------------------
# 9.2. Reproducible random results
# ------------------------------

# Using the same seed produces the same sequence
# when the same operations are performed.

rng_seeded = np.random.default_rng(seed=1)

print(rng_seeded.integers(low=1, high=101, size=5))

# Reinitialize with the same seed
rng_seeded = np.random.default_rng(seed=1)

print(rng_seeded.integers(low=1, high=101, size=5))

# Both arrays will be identical.


# ------------------------------
# 9.3. Random floating-point numbers
# ------------------------------

# Uniform distribution between -1.0 and 1.0

rand_floats = rng.uniform(low=-1.0, high=1.0, size=(3, 2))

print(rand_floats)


# ------------------------------
# 9.4. In-place array shuffling
# ------------------------------

arr = np.array([1, 2, 3, 4, 5])

print("Before:", arr)

rng.shuffle(arr)

print("After:", arr)

# shuffle() modifies the original array.


# ------------------------------
# 9.5. Random choice (sampling)
# ------------------------------

fruits = np.array(["🍎", "🍊", "🍌", "🥥", "🍍"])

# Select a single random element
selected_fruit = rng.choice(fruits)

print(selected_fruit)

# Select three random elements
selected_fruits = rng.choice(fruits, size=3)

print(selected_fruits)

# Generate a 3x3 array of random elements
fruit_grid = rng.choice(fruits, size=(3, 3))

print(fruit_grid)

# Select elements without duplicates
unique_fruits = rng.choice(fruits, size=3, replace=False)

print(unique_fruits)


# ============================================================
# END OF NUMPY REVISION CHEAT SHEET
# ============================================================

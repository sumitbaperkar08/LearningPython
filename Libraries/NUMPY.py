# numpy_functions_explained.py
"""
This file explains the most important functions in NumPy
with simple examples and comments.
"""

import numpy as np

# 1. Creating Arrays
arr = np.array([1, 2, 3, 4])
print("Array:", arr)

# 2. Multidimensional Array
matrix = np.array([[1, 2], [3, 4]])
print("Matrix:\n", matrix)

# 3. Array Properties
print("Shape:", arr.shape)
print("Dimensions:", arr.ndim)
print("Size:", arr.size)
print("Data Type:", arr.dtype)

# 4. Array Creation Functions
print("Zeros:", np.zeros((2, 3)))
print("Ones:", np.ones((2, 3)))
print("Full:", np.full((2, 2), 7))
print("Identity:", np.eye(3))
print("Arange:", np.arange(0, 10, 2))
print("Linspace:", np.linspace(0, 1, 5))

# 5. Indexing and Slicing
print("Element at index 1:", arr[1])
print("Slice [1:3]:", arr[1:3])
print("Matrix[0, 1]:", matrix[0, 1])

# 6. Math Operations
a = np.array([1, 2, 3])
b = np.array([4, 5, 6])
print("Add:", a + b)
print("Multiply by 2:", a * 2)
print("Square root:", np.sqrt(a))
print("Sum:", np.sum(a))

# 7. Reshape and Flatten
arr2 = np.array([[1, 2], [3, 4], [5, 6]])
print("Reshaped:", arr2.reshape(2, 3))
print("Flattened:", arr2.flatten())

# 8. Useful Functions
print("Max:", np.max(arr))
print("Min:", np.min(arr))
print("Mean:", np.mean(arr))
print("Std Dev:", np.std(arr))
print("Sorted:", np.sort(arr))

# 9. Random Numbers
print("Random floats:", np.random.rand(3))
print("Random int:", np.random.randint(1, 10))
print("Random normal:", np.random.randn(3))

# 10. Boolean Filtering
arr3 = np.array([1, 2, 3, 4, 5])
print("Filter > 3:", arr3[arr3 > 3])

# 11. Matrix Multiplication
a = np.array([[1, 2], [3, 4]])
b = np.array([[2, 0], [1, 2]])
print("Matrix Multiplication:\n", np.dot(a, b))

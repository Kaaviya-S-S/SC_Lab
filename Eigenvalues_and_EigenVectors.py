# eigen values and eigen vectors direct method

import numpy as np

m = int(input("Enter no. of rows: "))
n = int(input("Enter no. of columns: "))

print("Enter the elements of the matrix in single line seperated by space: ")
entries = list(map(float, input().split()))
matrix = np.array(entries).reshape(m, n)

print(f"\nGiven matrix:")
print(matrix)


eigenValues, eigenVectors = np.linalg.eig(matrix)

print(f"\nEigen values of the given matrix: ")
print(eigenValues)
print(f"\nEigen vectors of the given matrix: ")
print(eigenVectors)
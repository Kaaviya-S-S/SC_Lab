import numpy as np

def determinant(matrix):
    
    size = len(matrix)
    
    # Base case: 1x1 matrix
    if size == 1:
        return matrix[0][0]

    # Base case: 2x2 matrix
    if size == 2:
        return matrix[0][0] * matrix[1][1] - matrix[0][1] * matrix[1][0]

    det = 0
    for i in range(size):
        # expansion along 1st row
        mat = np.delete(matrix,0,0)
        submatrix = np.delete(mat,i,1)
        # Recursive calculation of the determinant
        sub_det = determinant(submatrix)
        # Update the determinant with the appropriate sign and factor
        det += ((-1) ** i) * matrix[0][i] * sub_det

    return det

# Example usage
matrix = np.array([[6, 1, 1, 3],
              [4, -2, 5, 1],
              [2, 8, 7, 6],
              [3, 1, 9, 7]])

det = determinant(matrix)
print("Determinant:", det)



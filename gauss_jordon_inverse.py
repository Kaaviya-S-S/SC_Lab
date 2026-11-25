import numpy as np

def gauss_jordan_inverse(matrix, tol=1e-12):
    A = np.copy(matrix)
    rows, cols = A.shape
    rank = 0
    
    for col in range(cols):
        if rank >= rows:
            break

        pivot_row = None
        for row in range(rank, rows):
            if abs(A[row, col]) > tol:
                pivot_row = row
                break
        
        if pivot_row is None:
            continue

        A[[rank, pivot_row]] = A[[pivot_row, rank]]
        A[rank] = A[rank] / A[rank, col]
        
        for row in range(rows):
            if row != rank:
                A[row] -= A[row, col] * A[rank]
        
        rank += 1

    A[np.abs(A) < tol] = 0

    return A, rank


if __name__=='__main__':  
    
    m = int(input("Enter no. of rows: "))
    n = int(input("Enter no. of columns: "))
    
    print("Enter the elements of the matrix in single line seperated by space: ")
    entries = list(map(float, input().split()))

    matrix = np.array(entries).reshape(m, n)
    print(f"\nGiven matrix:")
    print(matrix)
    
        
    if m!=n:
        print("The matrix is not square matrix!")
        print("Inverse cannot be found")
        
    else:
        #creating identity matrix for the matrix of given shape
        identity_matrix = np.eye(matrix.shape[0])
        result_matrix = np.hstack((matrix, identity_matrix))
        
        result_matrix_size = result_matrix.shape[0]
        
        solved_matrix,rank = gauss_jordan_inverse(result_matrix)
        inv_matrix = solved_matrix[:, result_matrix_size:]
        
        print(f"\nInverse matrix:")
        print(inv_matrix)
    
        print(f"\nRank: {rank}")
        
        
    
    
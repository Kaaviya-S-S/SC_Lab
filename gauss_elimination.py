import numpy as np

def gauss_jordan_elimination(matrix, tol=1e-12):
    A = np.copy(matrix)
    rows, cols = A.shape
    rank = 0
    
    for col in range(cols):
        if rank >= rows:
            break
        
        # Find the pivot row
        pivot_row = None
        for row in range(rank, rows):
            if abs(A[row, col]) > tol:
                pivot_row = row
                break
        
        if pivot_row is None:
            continue
        
        # Swap the pivot row with the current row
        A[[rank, pivot_row]] = A[[pivot_row, rank]]
        
        # Normalize the pivot row
        A[rank] = A[rank] / A[rank, col]
        
        # Eliminate all other entries in the pivot column
        for row in range(rows):
            if row != rank:
                A[row] -= A[row, col] * A[rank]
        
        rank += 1
    
    # Round very small values to zero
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
    
    rref,rank = gauss_jordan_elimination(matrix)
    print(f"\nRREF:")
    print(rref)

    print(f"\nRank: {rank}")
    
    
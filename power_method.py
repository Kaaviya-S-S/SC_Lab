import numpy as np

def matrix_multiplication(mat, X):
    m = len(mat)
    n = len(mat[0])
    p = len(X)
    q = len(X[0])
    
    result = np.zeros([m,q], dtype=float)
    
    for i in range(m):
        for j in range(q):
            for k in range(p):
                result[i][j] += mat[i][k] * X[k][j]
                
    return result




def power_method(matrix, X, tol):
    i = 1
    L = 1
    print(f"\nInitially:")
    print("X:")
    print(X)
    print("Lambda = ", L)
    
    while(True):
        
        X = matrix_multiplication(matrix, X)
        L_new = max(abs(X))

        X = X/L_new     #normalizing X by L_new
        
        print(f"\nIteration - {i}")
        print("X:")
        print(X)
        print("Lambda = ", L_new[0])
        
        if abs(L - L_new) > tol:
            if i>1000:
                break
            L = L_new
            i += 1
        else:
            break
        
    print(f"\n\nLargest Eigen Value : {L_new[0]}")
    print("Corresponding Eigen Vector: ")
    print(X)





if __name__=='__main__':  
    
    m = int(input("Enter no. of rows: "))
    n = int(input("Enter no. of columns: "))
    
    tol = float(input("Enter the tolerance value: "))
    
    print("Enter the elements of the matrix in single line seperated by space: ")
    entries = list(map(float, input().split()))
    matrix = np.array(entries).reshape(m, n)
    
    print("Enter initial approximation vector (mx1): ")
    entries = list(map(int, input().split()))
    X = np.array(entries).reshape(m, 1)
    
    print(f"\nGiven matrix:")
    print(matrix)
    
    power_method(matrix,X,tol)
    
    
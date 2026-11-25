import numpy as np

def getCofactor(r,c,mat):
    mat = np.delete(mat,r,0)
    mat = np.delete(mat,c,1)
    minor = np.linalg.det(mat) 
    cofactor = ((-1)**(r+c))*minor
    return cofactor
    

def inverse(B):
    m = len(B)
    n = len(B[0])
    cofactor_matrix = np.zeros([m,n], dtype=float)
    
    for i in range(m):
        for j in range(n):
            cofactor_matrix[i][j] = getCofactor(i,j,B)
    
    adj_matrix = np.transpose(cofactor_matrix)
    det_matrix = np.linalg.det(B) 
    
    if(det_matrix):
        inverse = adj_matrix / det_matrix
        return inverse
    else:
        return None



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



def inverse_power_method(matrix, X, tol):
    matrix = inverse(matrix)
    print(matrix)
    if matrix is None:
        print("Inverse Power method is not applicable since inverse does not exist")
        return
    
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
        
    print(f"\n\nSmallest Eigen Value : {1/L_new[0]}")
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
    
    inverse_power_method(matrix,X,tol)
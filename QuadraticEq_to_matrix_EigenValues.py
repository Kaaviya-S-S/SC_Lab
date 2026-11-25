import sympy as sp
import numpy as np

n = int(input("Enter no. of variables in the quadratic equation: "))
x = [sp.symbols(f'x{i}') for i in range(1,n+1)]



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

    while(True):
        X = matrix_multiplication(matrix, X)
        L_new = max(abs(X))

        X = X/L_new     #normalizing X by L_new
        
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
    
    print(f"\nEnter equation in terms of x1,x2,x3,...")
    eq = input(f"Enter Eq: ")
    Equation = sp.sympify(eq)
    
    matrix = sp.hessian(Equation, x)
    matrix = matrix/2
    matrix = np.array(matrix)
    print(f"\nMatrix form: ")
    print(matrix)

    print(f"\nTo find dominant Eigenvalues:")
    print("Enter initial approximation vector(nx1): ")
    entries = list(map(int, input().split()))
    X = np.array(entries).reshape(n, 1)
    tol = float(input("Enter the tolerance value: "))
    
    power_method(matrix,X,tol)
    
# trace, det, char_eq, eigen_values

import numpy as np
import sympy as sp

l = sp.symbols('l')
 
def calculate_determinant(matrix):
    size = len(matrix)
    
    # Base case
    if size == 1:
        return matrix[0][0]
    if size == 2:
        return matrix[0][0] * matrix[1][1] - matrix[0][1] * matrix[1][0]
    
    det = 0
    for i in range(size):
        # expansion along 1st row
        mat = np.delete(matrix,0,0)
        submatrix = np.delete(mat,i,1)
        # Recursive calculation of the determinant
        sub_det = calculate_determinant(submatrix)
        # Update the determinant with the appropriate sign and factor
        det += ((-1) ** i) * matrix[0][i] * sub_det

    return det



def calculate_trace(matrix):
    diag = matrix.diagonal()
    return sum(diag)



def matrix_2x2_charateristic_eq_solve(determinant, trace):
        
    Equation = sp.Eq(l**2 - trace*l + determinant,0)
    
    print(f"\ncharacteristic Equation: {Equation.lhs} = {Equation.rhs}")
    
    solutions = sp.solve(Equation, sp.Symbol('l'))
    print(f"Eigen Values: ", solutions)
    
    
    
def matrix_3x3_charateristic_eq_solve(determinant, trace, matrix):
    # eq: l**3 - (trace(A))*l**2 + (sum of minor along diagonal)*l - det(A) = 0
    minor_sum = 0
    for i in range(len(matrix)):
        mat = np.delete(matrix,i,0)
        mat = np.delete(mat,i,1)
        minor_sum += np.linalg.det(mat)
            
    Equation = sp.Eq(l**3 - trace*l**2 + minor_sum*l - determinant,0)
    
    print(f"\ncharacteristic Equation: {Equation.lhs} = {Equation.rhs}")
    
    solutions = sp.solve(Equation, sp.Symbol('l'))
    print(f"Eigen Values: ", solutions)





if __name__=='__main__':  
    
    m = int(input("Enter no. of rows: "))
    n = int(input("Enter no. of columns: "))
    
    print("Enter the elements of the matrix in single line seperated by space: ")
    entries = list(map(float, input().split()))
    matrix = np.array(entries).reshape(m, n)

    print(f"\nGiven matrix:")
    print(matrix)
    
    det = calculate_determinant(matrix)
    trace = calculate_trace(matrix)
    
    print(f"\nDeterminant: {det}")
    print(f"Trace: {trace}")
    
    if m==n==2:
        matrix_2x2_charateristic_eq_solve(det,trace)
    elif m==n==3:
        matrix_3x3_charateristic_eq_solve(det,trace,matrix)
    else:
        print("Enter 2x2 or 3x3 matrix!")
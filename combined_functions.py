import numpy as np
import sympy as sp

x = [sp.symbols(f'x{i}') for i in range(1,no_unknowns+1)]
eqns = []

no_eq = int(input("Enter no. of equations: "))
no_unknowns = int(input("Enter no. of unknowns: "))

def matrix_input():
    m = int(input("Enter no. of rows: "))
    n = int(input("Enter no. of columns: "))
    
    print("Enter the elements of the matrix in single line seperated by space: ")
    entries = list(map(float, input().split()))

    matrix = np.array(entries).reshape(m, n)
    print(f"\nGiven matrix:")
    print(matrix)
    return matrix


def equations_input():
    print(f"\nEnter equations in terms of x1,x2,x3,...")
    for i in range(1,no_eq+1):
    	eq = input(f"Enter Eq{i}: ")
    	eqns.append(eq.split('='))
        
    matrix = np.zeros([no_eq, no_unknowns + 1])
    matrix = Augumented_matrix(matrix)
    return matrix


def Augumented_matrix(matrix):
    for i in range(no_eq):
        eq = sp.sympify(eqns[i][0])
        for j in range(no_unknowns):
            matrix[i,j] = eq.coeff(x[j],1)          	#coeff(term,degree)
            matrix[i,no_unknowns] = float(eqns[i][1])   	#for constant term
    return matrix


def convert_RREF(matrix):
    mat = sp.Matrix(matrix)
    M_rref, pivot_columns = mat.rref()
    print(f"\nThe Reduced Row Echelon Form (RREF) is:")
    print(M_rref)


def convert_REF(matrix):
    mat = sp.Matrix(matrix)
    ref = mat.echelon_form()
    print(f"\nThe Row Echelon Form (REF) is:")
    print(ref)
    
    
def inverse(matrix):
    print(np.linalg.inv(matrix))
    
    
def solving_Eqns():   
    lhs = []
    rhs = []
    print(f"\nEnter equations in terms of x1,x2,x3,...")
    for i in range(1,no_eq+1):
        eq = input(f"Enter Eq{i}: ")
        lhs.append(eq.split('=')[0].strip())
        rhs.append(eq.split('=')[1].strip())
    #solving eqns
    sol = np.linalg.solve(lhs, rhs)
    print(sol)
    
    
if __name__=='__main__':  
    
    matrix = equations_input()
    matrix = matrix_input()
    
    matrix = Augumented_matrix(matrix)
    
    convert_RREF(matrix)
    convert_REF(matrix)
    inverse(matrix)
    solving_Eqns()
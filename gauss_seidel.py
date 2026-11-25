import sympy as sp
import numpy as np

tol = 0.0000001

no_eq = int(input("Enter no. of equations: "))
no_unknowns = int(input("Enter no. of unknowns: "))

x = [sp.symbols(f'x{i}') for i in range(1,no_unknowns+1)]

eqns = []

print(f"\nEnter equations in terms of x1,x2,x3,...")
for i in range(1,no_eq+1):
	eq = input(f"Enter Eq{i}: ")
	eqns.append(eq.split('='))
    
matrix = np.zeros([no_eq, no_unknowns + 1])

#-----------------------------------------------------------------------------------


def augumented_matrix(matrix):
    for i in range(no_eq):
        eq = sp.sympify(eqns[i][0])
        for j in range(no_unknowns): 
            matrix[i,j] = eq.coeff(x[j],1)          	    #coeff(term,degree)
            matrix[i,no_unknowns] = float(eqns[i][1])   	#for constant term
    print(f"\nAugumented matrix: ")
    print(matrix)



def make_diagonally_dominant(matrix):
    mat = matrix.copy()
    for i in range(no_unknowns):
        for j in range(no_unknowns):
            if i!=j:    #Try all possible combinations of swap!
                if not is_diagonally_dominant(mat):
                    mat[[i,j]] = mat[[j,i]]          #swap the rows to make it diagonally dominant!
                else:
                    print(mat)
                    matrix = mat
                    return matrix
    return None


def is_diagonally_dominant(matrix):
    D = np.diag(np.abs(matrix))  # Find diagonal coefficients
    S = np.sum(np.abs(matrix[:, :-1]), axis=1) - D   # Find row sum without diagonal and last column(constant term)
    if np.all(D > S):
        print(f'\nMatrix is strictly diagonally dominant')
        return True
    else:
        print('\nMatrix is NOT strictly diagonally dominant')
        print("Upon swapping...")
        return False



def gauss_siedel(values,matrix):
    print(f"\nTable of values for x1, x2, x3:")
    print(f"Initial values: {values}")
    count = 1
    while(True):
        prev_values = values.copy()
        
        for i in range(3):
            sum_terms = 0
            for j in range(3):
                if i != j:
                    sum_terms += matrix[i][j]*values[j]
            values[i] = (matrix[i][no_unknowns] - sum_terms)/matrix[i][i]
        
        print(f"Iteration {count}: {values}")

        if all(abs(values[i] - prev_values[i]) <= tol for i in range(no_unknowns)):
            break
            
        prev_values = values.copy()
        count += 1


if __name__=='__main__':  

    augumented_matrix(matrix)
    mat = make_diagonally_dominant(matrix)

    if mat is not None:
        initial_values = []
        print(f"\nEnter the initial values for: ")
        for i in range(1, no_unknowns+1):
            initial_values.append(float(input(f"x{i}: ")))
    
        gauss_siedel(initial_values,mat)    
    else: 
        print(f"\nMatrix is NOT strictly diagonally dominant!")
        print("Gauss siedel method cannot be applied!")
    
        







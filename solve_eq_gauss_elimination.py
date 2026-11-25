import sympy as sp
import numpy as np

no_eq = int(input("Enter no. of equations: "))
no_unknowns = int(input("Enter no. of unknowns: "))


x = [sp.symbols(f'x{i}') for i in range(1,no_unknowns+1)]

eqns = []



def Augumented_matrix(matrix):
    for i in range(no_eq):
        eq = sp.sympify(eqns[i][0])
        for j in range(no_unknowns):
            matrix[i,j] = eq.coeff(x[j],1)          	#coeff(term,degree)
            matrix[i,no_unknowns] = float(eqns[i][1])   	#for constant term
    return matrix




def find_rref(matrix, tol=1e-12):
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

    print(f"\nEnter equations in terms of x1,x2,x3,...")
    for i in range(1,no_eq+1):
    	eq = input(f"Enter Eq{i}: ")
    	eqns.append(eq.split('='))
        
    matrix = np.zeros([no_eq, no_unknowns + 1])
    
    
    matrix = Augumented_matrix(matrix)    
    print(f"\nAugumented matrix: ")
    print(matrix)
    rref,rank = find_rref(matrix)
    print(f"\nRREf: ")
    print(rref)
    print(f"\nRank: {rank}")
        
    if rank < no_eq:
        print("The given system of equations have 'No solution'")
                   
    else:
        equations = []
        solutions = []
        
        for i in range(no_eq):
            # Construct the left-hand side of the equation
            lhs_terms = []
            for j in range(no_unknowns):
                term = f'({rref[i, j]})*{x[j]}'
                lhs_terms.append(term)
            lhs = " + ".join(lhs_terms)
            
            # Create the equation using SymPy
            equation = sp.Eq(sp.sympify(lhs), rref[i, -1])
            equations.append(equation)
        
        
        print(f"\nThe solution:")
        for i in range(no_eq):
            solutions.append(list(sp.solveset(equations[i],x[i]))[0])
            if no_eq == no_unknowns:
                print(f'x{i+1} = {solutions[-1]}')
    
        
        if no_eq < no_unknowns:
            print("The given system has infinite solution!")
            free_var = no_unknowns - no_eq
            t = [sp.symbols(f't{i}') for i in range(1,free_var+1)]
            
            k=1
            for sol in solutions:
                for j in range(free_var):
                    solution = sol.subs(x[no_eq + j],t[j])
                    print(f'x{k} = {solution}')
                    k += 1
            #printing range
            print('For all ',end = '')
            free_var_list = [f'x{no_eq + i + 1} = t{i + 1}' for i in range(free_var)]
            free_vars_string = ', '.join(free_var_list) + ' >= 0'
            print(free_vars_string)
    
    

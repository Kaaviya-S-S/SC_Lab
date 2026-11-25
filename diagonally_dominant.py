import numpy as np


def make_diagonally_dominant(matrix):
    mat = matrix.copy()
    for i in range(3):
        for j in range(3):
            if(i!=j):
                if not is_diagonally_dominant(mat):
                    mat[[i,j]] = mat[[j,i]]          #swap the rows to make it diagonally dominant!
                    print(mat)
                else:
                    matrix = mat
                    return matrix



def is_diagonally_dominant(matrix):
    D = np.diag(np.abs(matrix))  # Find diagonal coefficients
    S = np.sum(np.abs(matrix[:, :-1]), axis=1) - D  
    # Find row sum without diagonal and last column(constant term)
    print(D,S)
    if np.all(D > S):
        print(f'Matrix is strictly diagonally dominant\n')
        return True
    else:
        print('Matrix is NOT strictly diagonally dominant')
        return False
        
    


def gauss_siedal(values,matrix):
    while(True):
        prev_values = values.copy()
        
        for i in range(3):
            sum_terms = 0
            for j in range(3):
                if i != j:
                    sum_terms += matrix[i][j]*values[j]
            values[i] = (matrix[i][3] - sum_terms)/matrix[i][i]
        
        print(values)
        if all(abs(values[i] - prev_values[i]) <= 0.0001 for i in range(3)):
            break
            
        
        prev_values = values.copy()



A = np.array([[4., 1., 2., 4.],  [1., 1., 3., 3.], [3., 5., 1., 7.]])
m = make_diagonally_dominant(A)



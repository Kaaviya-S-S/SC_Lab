import numpy as np

def transpose(matrix):
    mat = matrix.copy()
    m = len(mat)
    n = len(mat[0])
    res = np.zeros([m,n], dtype=float)
    
    for i in range(m):
        for j in range(n):
            res[i][j] = mat[j][i]
       	 
    return res



def Jacobi_method(matrix):
    A = matrix.copy()
    n = A.shape[0]
    R_final = np.eye(n)
     
    #step1 : check matrix is symmetric
    if not (np.array_equal(A, transpose(A))):
        print("The matrix is not symmetric.")
        print("Jacobi method is NOT applicable!")
        return
 
    while(True):
    	# step2 :find the largest off-diagonal element
        off_diag_max = 0
        p,q = 0,1          #index
        for i in range(n):
            for j in range(i+1, n):
                if abs(A[i,j]) > off_diag_max:
                    off_diag_max = abs(A[i,j])
                    p,q = i,j
                    
        # Finding theta
        #print(off_diag_max)
        #print(A[p,p] == A[q,q])
        if A[p,p] == A[q,q]:
            theta = np.pi/4 if A[p,p]>0 else -np.pi/4
        else:
            theta = 0.5 * np.arctan2( 2*A[p,q] , A[p,p]-A[q,q] )
           	 
            
        # compute sin and cos theta
        cos_theta = np.cos(theta)
        sin_theta = np.sin(theta)
          
        r_pp = cos_theta
        r_pq = -sin_theta
        r_qq = cos_theta
        r_qp = sin_theta
        
        # compute R matrix
        R = np.eye(n)
        R[p,p] = r_pp
        R[p,q] = r_pq
        R[q,p] = r_qp
        R[q,q] = r_qq
      
        R_final = R_final @ R
        #print(theta)
        #print(p,q)
        R_inv =transpose(R)   #since orthogonal --> inv(A) = transpose(A)
    
        D = R_inv @ A @ R
        D = D.round(5)             #round off to 5 decimal places
        #print(R_inv,"\n", A, "\n", R, "\n", D ,"\n", R_final,"\n\n")
       
        if ( np.array_equal( D, np.diag(np.diag(D)) ) ):
            return D, R_final
    
        A = D

        
if __name__=='__main__':  
    
    m = int(input("Enter no. of rows: "))
    n = int(input("Enter no. of columns: "))
    
    print("Enter the elements of the matrix in single line seperated by space: ")
    entries = list(map(eval,input().split()))
    matrix = np.array(entries).reshape(m,n)
    
    print(f"\nGiven matrix:")
    print(matrix,"\n\n")
    
    mat, R = Jacobi_method(matrix)
    
    print("Eigen values: ", np.diag(mat))
    print("Eigen vectors: ")
    for c in range(n):
        print("\t",R[:,c])


# 3 1 2 1 3 2 2 2 3
# Ans: 6.37228, 2, 0.627719 and {(0.84307, 0.84307, 1), (-1, 1, 0), (-0.59307,-0.59307,1)}

# 7 29 29 4

# 3 -1 1 -1 5 -1 1 -1 3

# 2 3 1 3 2 1 1 1 3

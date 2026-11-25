import numpy as np
import matplotlib.pyplot as plt

def QuadraticSpline(x, y):
    n = 3 * (len(x) - 1)   #no of unknowns corresponding to no of splines
    A = np.zeros([n, n])       # [a1 b1 c1 a2 b2 c2 ... an bn cn]x[ ]
    B = np.zeros([n, 1])

    # Generating at known data points (2n equations)
    #1st eq
    A[0, 0] = x[0]**2
    A[0, 1] = x[0]
    A[0, 2] = 1
    B[0, 0] = y[0]
    
    # 2*(x.shape[0]-2) eq --> for interior points
    i = 1   #--> row pointer
    k = 1   #for getting val from x
    for j in range(1, len(x)-1):
        A[i, (j-1)*3] = x[k]**2
        A[i, (j-1)*3 + 1] = x[k]
        A[i, (j-1)*3 + 2] = 1
        B[i, 0] = y[k]
        
        A[i+1, j*3] = x[k]**2
        A[i+1, j*3 + 1] = x[k]
        A[i+1, j*3 + 2] = 1
        B[i+1, 0] = y[k]
        
        i += 2
        j += 3
        k += 1
    
    # for last equation
    A[i, -3] = x[k]**2
    A[i, -2] = x[k]
    A[i, -1] = 1
    B[i, 0] = y[k]

    i+=1  #move the pointer to next row
    k+=1
    
    #equations for interior points
    for j in range(1, len(x)-1):
        A[i, (j-1)*3] = 2*x[j]           #a1
        A[i, (j-1)*3 + 1] = 1            #b1

        A[i, (j-1)*3 + 3] = -2*x[j]      #a2
        A[i, (j-1)*3 + 4] = -1           #b2
        
        B[i, 0] = 0
        i += 1
    
    #last row
    A[-1, 0] = 2
    B[-1, 0] = 0
    
    #---------------------------------------------------
    
    X = np.linalg.inv(A) @ B
    result = np.round(X, 5)
    print(A)
    print("\n",B)
    print("\n", result, "\n")
    
    res = result.reshape(n//3, 3)
    print("\n",res)
    
    return res
    
    #--------------------------------------------------
        

def print_equations(X, x):
    print()
    for i in range(len(X)): 
        print(f"f(x) = {X[i][0]}*x**2 + {X[i][1]}*x + {X[i][2]} \t [{x[i]} <= x <= {x[i+1]}]    ")



def predict(X, x, xnew):
    for i in range(len(X)):
        if xnew >= x[i] and xnew <= x[i+1]:
            ans = X[i][0]*(xnew)**2 + X[i][1]*xnew + X[i][2]
            return ans
        
        
        
def plotting(X, x, y, x_new, y_new):
    xval = np.linspace(x[0], x[-1], 1000)
    yval = [predict(X,x,val) for val in xval]

    plt.plot(xval, yval, label='Interpolating polynomial')
    plt.scatter(x, y, label='Data points', color='blue')
    plt.scatter(x_new, y_new, label='Interpolating points', color='red')
    
    plt.title("Quadratic spline")
    plt.legend()
    
    
    
    

x = np.array(input("Enter x-coordinates: ").split(), dtype=float) 
y = np.array(input("Enter y-coordinates: ").split(), dtype=float) 

xnew = eval(input("Predict at point: "))

X = QuadraticSpline(x,y)
print_equations(X, x)

ynew = predict(X, x, xnew)
print(ynew)

plotting(X, x, y, xnew, ynew)
import numpy as np
import matplotlib.pyplot as plt

def Find_Delta(y):
    delta_table = [y]
    print("\nInterpolation table: ")
    for k in range(len(y)):
        d = delta_table[k]
        print(d)
        delta = []
        for i in range(len(d)-1):
            val = d[i+1] - d[i]
            delta.append(round(val,3))
        if delta:
            delta_table.append(delta)
        
    return delta_table



def factorial(n):
    f = 1
    for i in range(1,n+1):
        f *= i
    return f


def forward_or_backward(xval, x):
    mid = (len(x)//2) + 1
    if( (xval >= x[0]) and (xval <= x[mid]) ):
        return "forward"
    else:
        return "backward"
    
     
def backward_p_calc(p,n):
    val = 1
    for j in range(n):
        val *= (p+j)
    return round(val,3)

def backward_interpolation(x, y, xval, p, delta_table):    
    yp = delta_table[0][-1] + p*delta_table[1][-1]
    for i in range(2,len(delta_table)):    
        yp += (backward_p_calc(p,i)/factorial(i)) * delta_table[i][-1]
    return round(yp,3)
    


def forward_p_calc(p,n):
    val = 1
    for j in range(n):
        val *= (p-j)
    return round(val,3)
    
def forward_interpolation(x, y, xval, p, delta_table):    
    yp = delta_table[0][0] + p*delta_table[1][0]
    for i in range(2,len(delta_table)):    
        yp += (forward_p_calc(p,i)/factorial(i)) * delta_table[i][0]
    return round(yp,3)
    
#-------------------------------------------------------------------------    
    
def differentiation_forward(delta_table, index, x):
    term = 0
    h = x[1] - x[0]
    n = len(x)
    for i in range(1, n-index):
        #print(i,delta_table[i][index])
        term += ((-1)**(i+1))*(1/i)*(delta_table[i][index])
    return round(term/h, 3)


def differentiation_backward(delta_table, index, x):
    print(index)
    term = 0
    h = x[-1] - x[-2]
    n = len(x)
    print(n)
    for i in range(1, index):
        #print(i,delta_table[i][index-i])
        term += (1/i)*delta_table[i][index-i]
    return round(term/h, 3)


#-----------------------------------------------------------------------------

def Interpolation(x, y, xval, delta_table):
    interpolation = forward_or_backward(xval, x)
    
    if interpolation=="forward":
        p = (xval - x[0])/(x[1]-x[0])
        yval = forward_interpolation(x,y,xval,p,delta_table)
        return yval
  	 
    else:
        p = (xval - x[-1])/(x[-1]-x[-2])
        yval = backward_interpolation(x,y,xval,p,delta_table)
        return yval


def plot_interpolating_polynomial(x, y, x_new, y_new, delta_table):
    xval = np.linspace(min(x), max(x), 100)
    yval = [Interpolation(x,y,val,delta_table) for val in xval]
    
    plt.plot(xval, yval, label='Interpolating polynomial')
    plt.scatter(x, y, label='Data points', color='blue')
    plt.scatter(x_new, y_new, label='Interpolating points', color='red')
    
    plt.title("Newton's forward/backward Interpolation")
    plt.legend()
        
#-----------------------------------------------------------------------------

   
if __name__=="__main__":
        
    x =[]
    y = []
    
    n = int(input("Enter no. of 'x,y' points: "))
    
    print("Enter all the x-points: ")
    x = list(map(float, input().split()))
    print("Enter all the y-points: ")
    y = list(map(float, input().split()))
    
    xval = float(input("\nEnter x-value to find y-value for: "))
    
    delta_table = Find_Delta(y)
    
    interpolation = forward_or_backward(xval, x)
    
    if interpolation=="forward":
        p = (xval - x[0])/(x[1]-x[0])
        #print("p = ", p)
        print("\nx = ", xval)
        yval = forward_interpolation(x,y,xval,p,delta_table)
        print("y = ", yval)
        
    else:
        p = (xval - x[-1])/(x[-1]-x[-2])
        #print("p = ", p)
        print("\nx = ", xval)
        yval = backward_interpolation(x,y,xval,p,delta_table)
        print("y = ", yval)
    
    plot_interpolating_polynomial(x, y, xval, yval, delta_table)
    
    #--------------------------------------------------------------------------
    
    #Numerical Differentiation
    xval = float(input("\nDifferentaite at x =  "))

    index = 0
    isFound = False
    for i in range(n):
        if x[i] - xval < 0.001:
            index = i
            isFound = True
    
    if isFound==False:
        print("Invalid point!!")
    else:        
        interpolation = forward_or_backward(xval, x)
        if interpolation=="forward":
            res = differentiation_forward(delta_table, index, x)
            print("\ndy/dx at x =", xval, " is ", res)
        else:
            res = differentiation_backward(delta_table, index, x)
            print("\ndy/dx at x=", xval, " is ", res)
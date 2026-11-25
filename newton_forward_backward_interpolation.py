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
   
   
   
def print_polynomial(delta_table, x):
    n = len(x)
    h = x[1] - x[0]
    poly_terms = []
   
    for i in range(n):
        val = delta_table[i][0] / (factorial(i)*(h**i))
        term = f'{val:.2f}'
        for j in range(i):
            term += f'*(x-{x[j]:.2f})'
        poly_terms.append(term)
   
    polynomial = ' + '.join(poly_terms)
    print(polynomial)
   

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
    xval = np.linspace(x[0], x[-1], 1000)
    yval = [Interpolation(x,y,val,delta_table) for val in xval]
   
    plt.plot(xval, yval, label='Interpolating polynomial')
    plt.scatter(x, y, label='Data points', color='blue')
    plt.scatter(x_new, y_new, label='Interpolating points', color='red')
   
    plt.title("Newton's Forwaard/Backward Difference")
    plt.legend()
   
   
   
   
   
if __name__=="__main__":  
    x = []
    y = []
   
    n = int(input("Enter no. of 'x,y' points: "))
   
    print("Enter the corresponding (x,y) points: ")
    for _ in range(n):
        xval,yval = input().split()
        x.append(float(xval))
        y.append(float(yval))
    
   
    print("\nEnter new set of x-values to find y-value for: ")
    x_new = list(map(float, input().split()))
   
    delta_table = Find_Delta(y)
       
    print("\nInterpolating polynomial:")
    print_polynomial(delta_table, x)
   
    print("\nInterpolated value:")
    y_new = []
    for xval in x_new:
        yval = Interpolation(x, y, xval, delta_table)
        y_new.append(yval)
        print("x=", xval, "  y=", yval)
   
   
    plot_interpolating_polynomial(x, y, x_new, y_new, delta_table)

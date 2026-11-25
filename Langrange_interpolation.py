import numpy as np
import matplotlib.pyplot as plt


def numerator(x, xval, x_term):
    numerator = 1
    for val in x:
        if val != x_term:
            numerator *= (xval - val)
    return numerator      


def denominator(x, x_term):
    denominator = 1
    for val in x:
        if val != x_term:
            denominator *= (x_term - val)
    return denominator      



def Lagrange_interpolation(x, y, xval):
    yval = 0
    for i in range(len(y)):
        yval += ( numerator(x,xval,x[i])/denominator(x,x[i]) ) * y[i]
    return round(yval,3)



def print_polynomial(x,y):
    n = len(x)
    poly_terms = []
    for i in range(n):
        d = denominator(x,x[i])
        term = f'[{y[i]:.2f}/{d}]'
        for j in range(n):
            if i!=j:
                term += f'*(x-{x[j]:.2f})' 
        poly_terms.append(term)
   
    polynomial = ' + '.join(poly_terms)
    print(polynomial)


def plot_interpolating_polynomial(x, y, x_new, y_new):
    xval = np.linspace(x[0], x[-1], 1000)
    yval = [Lagrange_interpolation(x,y,val) for val in xval]

    plt.plot(xval, yval, label='Interpolating polynomial')
    plt.scatter(x, y, label='Data points', color='blue')
    plt.scatter(x_new, y_new, label='Interpolating points', color='red')
    
    plt.title("Lagrange's Interpolation")
    plt.legend()

 

if __name__=="__main__":

    x =[]
    y = []
   
    n = int(input("Enter no. of 'x,y' points: "))
   
    print("Enter the corresponding (x,y) points: ")
    for _ in range(n):
        xval,yval = input().split()
        x.append(float(xval))
        y.append(float(yval))

    
    print("\nEnter new set of x-values to find y-value for: ")
    x_new = list(map(float, input().split()))

   
    print("\nInterpolating polynomial:")
    print_polynomial(x,y)
   
    print("\nInterpolated value:")
    y_new = []
    for xval in x_new:
        yval = Lagrange_interpolation(x,y,xval)
        y_new.append(yval)
        print("x=", xval, "  y=", yval)
     
    plot_interpolating_polynomial(x, y, x_new, y_new)
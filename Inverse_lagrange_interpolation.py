import numpy as np
import matplotlib.pyplot as plt


def numerator(y, yval, y_term):
    numerator = 1
    for val in y:
        if val != y_term:
            numerator *= (yval - val)
    return numerator      


def denominator(y, y_term):
    denominator = 1
    for val in y:
        if val != y_term:
            denominator *= (y_term - val)
    return denominator      



def Inverse_Lagrange_interpolation(x, y, yval):
    xval = 0
    for i in range(len(y)):
        xval += ( numerator(y,yval,y[i])/denominator(y,y[i]) ) * x[i]
    return round(xval,3)



def print_polynomial(x,y):
    n = len(x)
    poly_terms = []
    for i in range(n):
        d = denominator(x,x[i])
        term = f'[{x[i]:.2f}/{d}]'
        for j in range(n):
            if i!=j:
                term += f'*(y-{y[j]:.2f})' 
        poly_terms.append(term)
   
    polynomial = ' + '.join(poly_terms)
    print(polynomial)


def plot_interpolating_polynomial(x, y, x_new, y_new):
    yval = np.linspace(y[0], y[-1], 1000)
    xval = [Inverse_Lagrange_interpolation(x,y,val) for val in yval]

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

    
    print("\nEnter new set of y-values to find x-value for: ")
    y_new = list(map(float, input().split()))

   
    print("\nInterpolating polynomial:")
    print_polynomial(x,y)
   
    print("\nInterpolated value:")
    x_new = []
    for yval in y_new:
        xval = Inverse_Lagrange_interpolation(x,y,yval)
        x_new.append(xval)
        print("x=", xval, "  y=", yval)
     
    plot_interpolating_polynomial(x, y, x_new, y_new)
    
    
    
    

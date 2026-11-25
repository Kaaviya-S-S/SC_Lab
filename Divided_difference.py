import numpy as np
import matplotlib.pyplot as plt

def Find_Delta(y):
    delta_table = [y]
    print("\nDivided difference table: ")
    for k in range(len(y)):
        d = delta_table[k]
        print(d)
        delta = []
        for i in range(len(d)-1):
            val = (d[i+1] - d[i])/(x[i+k+1] - x[i])
            delta.append(val)
        if delta:
            delta_table.append(delta)
       
    return delta_table



def difference_term(n, xval, x):
    term = 1
    for i in range(n):
        term *= (xval - x[i])
    return term
   
   
def divided_difference(x, y, xval, delta_table):
    yval = delta_table[0][0]
    for i in range(1,len(x)):
        yval +=  difference_term(i, xval, x) * delta_table[i][0]
   
    return yval
   
 
def print_polynomial(delta_table, x):
    n = len(x)
    poly_terms = []
    for i in range(n):
        term = f'{delta_table[i][0]:.2f}'
        for j in range(i):
            term += f'*(x-{x[j]:.2f})'
        poly_terms.append(term)
   
    polynomial = ' + '.join(poly_terms)
    print(polynomial)



def plot_interpolating_polynomial(x, y, x_new, y_new, delta_table):
    xval = np.linspace(min(x), max(x), 100)
    yval = [divided_difference(x,y,val,delta_table) for val in xval]
    
    plt.plot(xval, yval, label='Interpolating polynomial')
    plt.scatter(x, y, label='Data points', color='blue')
    plt.scatter(x_new, y_new, label='Interpolating points', color='red')
    
    plt.title("Newton's Divided Difference")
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
    
    delta_table = Find_Delta(y)
   
    print("\nInterpolating polynomial:")
    print_polynomial(delta_table, x)
   
    print("\nInterpolated value:")
    y_new = []
    for xval in x_new:
        yval = divided_difference(x,y,xval,delta_table)
        y_new.append(yval)
        print("x=", xval, "  y=", round(yval,3))
     
    plot_interpolating_polynomial(x, y, x_new, y_new, delta_table)
        
        

'''
654 658 659 661
2.8156 2.8182 2.8189 2.8202

Find  656

4 48
5 100
7 294
10 900
11 1210
13 2028

'''
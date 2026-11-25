import sympy
from sympy import *
from math import *
import numpy as np
import matplotlib.pyplot as plt

x = symbols('x')
f = Function('f')(x)
tol = 0.001

print("Newton-Raphson Method: ")
eq = input("Enter the equation: ")
f = sympify(eq)

print("Enter the intervals [a,b]:")
a = float(input("Enter a: "))
b = float(input("Enter b: "))
f_a = f.subs(x,a)
f_b = f.subs(x,b)

# Plot the data
xval = np.linspace(a,b,1000)
yval = [f.subs(x, val) for val in xval]
plt.plot(xval, yval)
plt.axhline(0, color='black', linewidth=0.7)
plt.axvline(0, color='black', linewidth=0.7)
plt.xlabel('x')
plt.ylabel('f(x)')
plt.title('Plot of the Function')
plt.grid(True)
plt.show()


"""
if(abs(f_a) < abs(f_b)):
    x0 = a
else:
    x0 = b
    
"""

x0 = (a+b)/2
if(f_a*f_b < 0):
    while True:
        xn = x0 - ((f.subs(x,x0))/(diff(f,x)).subs(x,x0)).evalf()
        #print(x0,xn)
        if (xn - x0 <= tol):
            break
        x0 = xn
        
    print("The value of root is : ", '%.4f'%xn)
    
else:
    print("Newton Raphson Method is not applicable!")



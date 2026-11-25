import sympy
from sympy import *
from math import *
import numpy as np
import matplotlib.pyplot as plt

x = symbols('x')
f = Function('f')(x)
tol = 0.001

print("Bisection Method: ")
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
plt.xlabel('x')
plt.ylabel('f(x)')
plt.title('Graph of the function')
plt.axhline(0, color='black', linewidth=0.5)
plt.axvline(0, color='black', linewidth=0.5)
plt.grid(color='gray', linestyle='--', linewidth=0.5)
plt.grid(True)
plt.show()

if(f_a*f_b < 0):
    while abs(b-a) >= tol:
        c = (a+b)/2
        f_c =  f.subs(x,c)
        if(f_a*f_c > 0):
            a = c
        elif(f_a*f_c < 0):
            b = c
        else:
            break
    print("The value of root is : ", '%.4f'%c)
    
else:
    print("Bisection method is not applicable!")

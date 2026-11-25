from sympy import *
from math import *
import numpy as np
import matplotlib.pyplot as plt

x = symbols('x')
f = Function('f')(x)
tol = 0.001

print("Regula Falsi Method: ")
eq = input("Enter the equation: ")
f = sympify(eq)

print("Enter the intervals [a,b]:")
a = float(input("Enter a: "))
b = float(input("Enter b: "))
f_a = f.subs(x,a).evalf(10)
f_b = f.subs(x,b).evalf(10)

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

if(f_a*f_b < 0):
    c = a
    while abs(b-a) >= tol:
        f_a = f.subs(x,a).evalf(10)
        f_b = f.subs(x,b).evalf(10)
        c = ((a*f_b) - (b*f_a))/(f_b - f_a)
        f_c =  f.subs(x,c).evalf(10)         
        if(f_a*f_c > 0):
            a = c
        elif(f_a*f_c < 0):
            b = c
        else:
            break
    print("The value of root is : ", '%.4f'%c)
    
else:
    print("Regula Falsi method is not applicable!")

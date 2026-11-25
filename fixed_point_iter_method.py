from sympy import *
from math import *
import numpy as np
import matplotlib.pyplot as plt

x,y = symbols('x,y')
f = Function('f')(x)
temp = Function('temp')(y)
tol = 0.001

print("Fixed point iteration Method: ")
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

temp = str(f)
temp = temp.replace('x','y',1)
temp = sympify(temp)
sol = solve(temp,y)[0]
print(sol)

if(f_a*f_b < 0):
    xo = a+b/2
    g = sol
    #print(g)  
    g_diff = ((diff(g,x)).subs(x,xo)).evalf(10)
    #print(g_diff)
    
    if(abs(g_diff) < 1):
        while True:
            xn = g.subs(x,xo).evalf(10)
            if (xn - xo <= tol):
                break   
            xo = xn
            
        print("The value of root is : ", '%.4f'%xn)
        
    else:
        print("Fixed point iteration Method is not applicable!")
    
else:
    print("Enter a valid 'a' and 'b'!")

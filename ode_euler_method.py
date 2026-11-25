from sympy import *

x, y = symbols('x y')   # define symbols x and y
f = Function('f')(x,y)  # dy/dx


def eulers_method(f, x0, y0, h, xval):
    while(True):
        print("x:", x0, "\ty:", y0)
        if x0==xval:
            break
   	 
        y_ = f.subs({x:x0, y:y0}).evalf()    
        y_new = y0 + h*y_

        x0 = round(x0 + h, 3)
        y0 = round(y_new, 3)

    return round(y_new,3)

    

eq = input("Enter the function dy/dx = ")
f = sympify(eq)

xval = eval(input("Approximate y at x = "))
x0 = eval(input("Enter the initial value of x: "))
y0 = eval(input("Enter the corresponding value of y: "))

h = eval(input("Enter the step size (h): "))

ans = eulers_method(f, x0, y0, h, xval)
print("\nAt x =", xval, ", approximated y =", ans)

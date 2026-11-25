from sympy import *

x, y = symbols('x y')   # define symbols x and y
f = Function('f')(x,y)  # dy/dx


def runge_kutta_forth_order_method(f, x0, y0, h, xval):
    
    k1 = h*f.subs({x:x0, y:y0}).evalf()

    x_ = x0 + (1/2)*h
    y_ = y0 + (1/2)*k1
    k2 = h*f.subs({x:x_, y:y_}).evalf()

    x_ = x0 + (1/2)*h
    y_ = y0 + (1/2)*k2
    k3 = h*f.subs({x:x_, y:y_}).evalf()

    x_ = x0 + h
    y_ = y0 + k3
    k4 = h*f.subs({x:x_, y:y_}).evalf()

    k = (1/6)*(k1 + 2*k2 + 2*k3 + k4)
    return round(k,4)
    

eq = input("Enter the function dy/dx = ")
f = sympify(eq)

xval = eval(input("Approximate y at x = "))
x0 = eval(input("Enter the initial value of x: "))
y0 = eval(input("Enter the corresponding value of y: "))

h = eval(input("Enter the step size (h): "))

# Apply RK4 repeatedly to reach xval
while x0 < xval:
    k = runge_kutta_forth_order_method(f, x0, y0, h, xval)
    y0 += k
    x0 += h
    
print("\nAt x =", x0, ", approximated y =", y0)

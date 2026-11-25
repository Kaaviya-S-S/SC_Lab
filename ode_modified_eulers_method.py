from sympy import *

x, y = symbols('x y')   # define symbols x and y
f = Function('f')(x,y)  # dy/dx


def predicted(x0, y0, h):
	y_ = f.subs({x:x0, y:y0}).evalf()
	return round((y0 + h*y_), 3)

def corrected(x0, y0, x1, y1p, h):
    tol = 1e-4   
    while(True):
        y1c_ = y0 + (h/2)*( f.subs({x:x0, y:y0}).evalf() + f.subs({x:x1, y:y1p}).evalf() )
        y1c = round(y1c_, 4)
        print(y1p, y1c)
        if abs(y1p - y1c) <= tol:
            break
        y1p = y1c
    return y1c


def modified_eulers_method(f, x0, y0, h, xval):
    print("x0:", x0, "\ty0:", y0, xval)
    while x0 < xval:
        x1 = round(x0 + h, 3)
        print(x1)
        y1p = predicted(x0, y0, h)
        y1c = corrected(x0, y0, x1, y1p, h)
        x0 = x1
        y0 = y1c
    return y1c

    

eq = input("Enter the function dy/dx = ")
f = sympify(eq)

xval = eval(input("Approximate y at x = "))
x0 = eval(input("Enter the initial value of x: "))
y0 = eval(input("Enter the corresponding value of y: "))

h = eval(input("Enter the step size (h): "))

print(xval, x0, y0, h)

ans = modified_eulers_method(f, x0, y0, h, xval)
print("\nAt x =", xval, ", approximated y =", ans)

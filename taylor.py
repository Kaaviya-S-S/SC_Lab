from sympy import *

x, y = symbols('x y')   # define symbols x and y
f = Function('f')(x,y)  # dy/dx


def factorial(n):
    fact = 1
    for i in range(1,n+1):
        fact *= i
    return fact


def taylors_method(f, x0, y0, h, xval):
    res = y0
    for i in range(1,4):
        y_diff_point = diff(f,x,i-1).subs({x:x0, y:y0}).evalf()
        print(y_diff_point)
        res += ((x - x0)**i /factorial(i)) * y_diff_point
        
        print(res)
    return res

    

eq = input("Enter the function dy/dx = ")
f = sympify(eq)
'''
xval = eval(input("Approximate y at x = "))
x0 = eval(input("Enter the initial value of x: "))
y0 = eval(input("Enter the corresponding value of y: "))
h = eval(input("Enter the step size (h): "))
'''
x0=0
y0=1
print(f.diff(x,y))

#ans = taylors_method(f, x0, y0, h, xval)
#print("\nAt x =", xval, ", approximated y =", ans)

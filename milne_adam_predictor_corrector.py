from sympy import *

x, y = symbols('x y')   # define symbols x and y
f = Function('f')(x,y)  # dy/dx


def Milne_predictor_corrector(f, xval, yval, x_new, h):
    y_ = [f.subs({x: x_value, y: y_value}).evalf() for x_value, y_value in zip(xval,yval)]
    n = len(y_) - 1

    #predictor
    yp = yval[n-3] + (4* h/3)*(2*y_[n-2] - y_[n-1] + 2*y_[n])

    #corrector
    xn = xval[-1] + h
    ytemp = f.subs({x: xn, y: yp}).evalf()
    yc = yval[n-1] + (h/3)*(y_[n-1] + 4*y_[n] + ytemp)

    return round(yc, 4), yp, xn


def AdamsBashforth_predictor_corrector(f, xval, yval, x_new, h):
    y_ = [f.subs({x: x_value, y: y_value}).evalf() for x_value, y_value in zip(xval,yval)]
    n = len(y_) - 1
    
    #predictor
    yp = yval[n] + (h/24)*(55*y_[n] - 59*y_[n-1] + 37*y_[n-2] - 9*y_[n-3])
    
    #corrector
    xn = xval[-1] + h
    ytemp = f.subs({x: xn, y: yp}).evalf()
    yc = yval[n] + (h/24)*(9*ytemp + 19*y_[n] - 5*y_[n-1] + y_[n-2])

    return round(yc, 4), yp, xn
    



eq = input("Enter the function dy/dx = ")
f = sympify(eq)
xval = []
yval = []

h = eval(input("Enter the step size (h): "))

print("Enter 4 initial x-values and corresponding y-values: ")
for _ in range(4):
    val1, val2 = input().split()
    xval.append(float(val1))
    yval.append(float(val2))

x_new = eval(input("Approximate using Milne's and Adam's method at x = "))


print("\nUsing Milne's method")
print(f"At x = {x_new}")
M_xval = xval.copy()  
M_yval = yval.copy()  
while M_xval[-1] < x_new:
    yc, yp, xn = Milne_predictor_corrector(f, M_xval, M_yval, x_new, h)
    M_xval.append(xn)
    M_yval.append(yc)
    #print(M_xval)
    #print(M_yval)
print("predicted y: ", yp)
print("corrected y: ", yc)
        

print("\nUsing Adams_Bashforth method")
print(f"At x = {x_new}")
A_xval = xval.copy()
A_yval = yval.copy()
while A_xval[-1] < x_new:
    yc, yp, xn = AdamsBashforth_predictor_corrector(f, A_xval, A_yval, x_new, h)
    A_xval.append(xn)
    A_yval.append(yc)
    #print(A_xval)
    #print(A_yval)
print("predicted y: ", yp)
print("corrected y: ", yc)




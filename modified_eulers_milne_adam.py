from sympy import *

x, y = symbols('x y')   # define symbols x and y
f = Function('f')(x,y)  # dy/dx


def predicted(x0, y0, h):
	y_ = f.subs({x:x0, y:y0}).evalf()
	return round((y0 + h*y_), 3)

def corrected(x0, y0, x1, y1p, h):
    tol = 0.01 
    while(True):
        y1c_ = y0 + (h/2)*( f.subs({x:x0, y:y0}).evalf() + f.subs({x:x1, y:y1p}).evalf() )
        y1c = round(y1c_, 4)
        if abs(y1p - y1c) <= tol:
            break
        y1p = y1c
    return y1c

def modified_eulers_method(f, x0, y0, h, xval):
    while x0 < xval:
        x1 = round(x0 + h, 3)
        y1p = predicted(x0, y0, h)
        y1c = corrected(x0, y0, x1, y1p, h)
        x0 = x1
        y0 = y1c
    return y1c

    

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

x0 = eval(input("Enter the initial value of x: "))
y0 = eval(input("Enter the corresponding value of y: "))
h = eval(input("Enter the step size (h): "))

xval.append(x0)
yval.append(y0)

print("Enter 3 x-values to compute using modified euler's method:")
for _ in range(3):
    xval.append(eval(input()))

x_new = eval(input("Approximate using Milne's and Adam's method at x = "))

for i in range(1, len(xval)):
    val = modified_eulers_method(f, x0, y0, h, xval[i])
    yval.append(val)
    
print(xval)
print(yval)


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




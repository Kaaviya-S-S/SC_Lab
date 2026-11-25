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

print("Enter 3 x-values to compute using RK-4:")
for _ in range(3):
    xval.append(eval(input()))

x_new = eval(input("Approximate using Milne's and Adam's method at x = "))

for i in range(1, len(xval)):
    # Apply RK4 repeatedly to reach xval
    while x0 < xval[i]:
        k = runge_kutta_forth_order_method(f, x0, y0, h, xval[i])
        y0 += k
        x0 += h
    yval.append(y0)
    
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




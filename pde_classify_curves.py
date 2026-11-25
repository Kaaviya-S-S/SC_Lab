import numpy
from sympy import *

x,y = symbols('x y')
u = Function('u')(x,y)


def determine(pde, xval, yval):
    A = pde.lhs.coeff(diff(u,x,x))
    B = pde.lhs.coeff(diff(u,x,y))
    C = pde.lhs.coeff(diff(u,y,y))

    a = A.subs({x:xval, y:yval})
    b = B.subs({x:xval, y:yval})
    c = C.subs({x:xval, y:yval})
    
    d = b**2 - 4*a*c
    print(pde)
    print(d)
    
    if d==0:
        print("parabolic")
    elif d < 0:
        print("elliptic")
    elif d > 0:
        print("hyperbolic")
    

pde = Eq(
      (x*y) * diff(u,x,x) -
      (x+y) * diff(u,y,y) +
      2 * diff(u,x,y),
      0 )

xval=2
yval=3
determine(pde, xval, yval)
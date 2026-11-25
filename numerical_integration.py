from sympy import symbols, Function, sympify, integrate, pi

x = symbols('x')
f = Function('f')(x)


def trapezoidal(a,b,n,f):
    h = (b-a)/n                 #step size
    y0 = f.subs(x,a)
    yn = f.subs(x,b)
    ordinates = 0
    for i in range(1,n):
        ordinates += f.subs(x, (a + i*h))
    res = (h/2)*((y0 + yn) + 2*ordinates)
    return round(res,3)


def simpsons_one_third(a,b,n,f):
    if n%2!=0:                  #no of intervals odd --> not applicable
        print("Simpson's 1/3rd rule: Method not applicable!")
        return None
        
    else:
        h = (b-a)/n             #step size
        y0 = f.subs(x,a)
        yn = f.subs(x,b)
        odd_ordinates = 0
        even_ordinates = 0
        for i in range(1,n):
            if i%2==0:
                even_ordinates += f.subs(x, (a + i*h))
            else:
                odd_ordinates += f.subs(x, (a + i*h))
        
        res = (h/3)*( (y0+yn) + 4*odd_ordinates + 2*even_ordinates )
        return round(res,3)
    
    

def simpsons_three_eighth(a,b,n,f):
    if n%3!=0:                  #no of intervals not multiple of 3 --> not applicable
        print("Simpson's 3/8th rule: Method not applicable!")
        return None
    else:
        h = (b-a)/n             #step size
        y0 = f.subs(x,a)
        yn = f.subs(x,b)
        three_multiple_ordinates = 0
        ordinates = 0
        for i in range(1,n):
            if i%3==0:
                three_multiple_ordinates += f.subs(x, (a + i*h))
            else:
                ordinates += f.subs(x, (a + i*h))
        
        res = (3*h/8)*( (y0+yn) + 3*ordinates + 2*three_multiple_ordinates )
        return round(res,3)


def actual_intergation(a,b,f):
    res = integrate(f, (x, a, b))
    return round(res,3)


def calculate_error(trapezoidal_res, simpsons_one_third_res, simpsons_three_eighth_res, actual_res):
    error1 = abs(actual_res - trapezoidal_res)
    error2 = abs(actual_res - simpsons_one_third_res)
    error3 = abs(actual_res - simpsons_three_eighth_res)
    
    if error1 < error2 and error1 < error3:
        print("\nTrapezoidal rule is more accurate!")
    elif error2 < error3:
        print("\nSimpson's 1/3rd rule is more accurate!")
    else:
        print("\nSimpson's 3/8th rule is more accurate!")






eq = input("Enter the function f(x): ")
f = sympify(eq)

a = float(eval(input("Enter lower limit: ")))
b = float(eval(input("Enter upper limit: ")))
n = int(input("Enter no. of intervals: "))

trapezoidal_res = trapezoidal(a,b,n,f)
if trapezoidal_res:
    print("\nTrapezoidal rule: ", trapezoidal_res)
    
simpsons_one_third_res = simpsons_one_third(a,b,n,f)
if simpsons_one_third_res:
    print("Simpson's 1/3rd rule: ", simpsons_one_third_res)

simpsons_three_eighth_res = simpsons_three_eighth(a,b,n,f)
if simpsons_three_eighth_res:
    print("Simpson's 3/8th rule: ", simpsons_three_eighth_res)
    
actual_res = actual_intergation(a,b,f)
print("Actual integration: ",actual_res)

if trapezoidal_res and simpsons_one_third_res and simpsons_three_eighth_res:
    calculate_error(trapezoidal_res, simpsons_one_third_res, simpsons_three_eighth_res, actual_res)
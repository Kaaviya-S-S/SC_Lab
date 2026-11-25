import numpy as np
import matplotlib.pyplot as plt


def numerator(x, xval, x_term):
    numerator = 1
    for val in x:
        if val != x_term:
            numerator *= (xval - val)
    return numerator      


def denominator(x, x_term):
    denominator = 1
    for val in x:
        if val != x_term:
            denominator *= (x_term - val)
    return denominator      


def Lagrange_interpolation(x, y, xval):
    yval = 0
    for i in range(len(y)):
        yval += ( numerator(x,xval,x[i])/denominator(x,x[i]) ) * y[i]
    return round(yval,3)



def calculate_CDF(y):
    y_terms = []
    terms = 0
    for t in y:
        terms += t 
        y_terms.append(terms)
    return y_terms
    


if __name__=="__main__":
    
    x =[]
    y = []
   
    n = int(input("Enter no. of 'x,y' points: "))
    
    print("Enter the corresponding (x,y) points: ")
    for _ in range(n):
        xval,yval = input().split()
        val = float(xval.split("-")[1])
        x.append(float(val))
        y.append(float(yval))
    CDF = calculate_CDF(y)
    
    print("X : ",x)
    print("CDF : ", CDF)
    
    print("\nEnter new set of x range to find y-value for: ")
    LB, UB = map(float, input().split('-'))
    
    print("\nInterpolated value:")
    yval_LB = Lagrange_interpolation(x,CDF,LB)
    yval_UB = Lagrange_interpolation(x,CDF,UB)
    res = yval_UB - yval_LB
    print(f"X = {LB}-{UB}")
    print("Y = ",round(res))
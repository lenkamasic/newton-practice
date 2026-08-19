""" This code uses the Newton method to optimize any inputted function f(x). Functions in the code below include deriv, which finds the derivative of any function, my_function, which is the specified function x^2, and optimize, which is the core optimizing function."""


#Derivative function
""" function returning the derivative of an input function """
def deriv(function, x, e):
    
    derivative = (function(x + e) - function(x))/e
    
    return derivative


""" Function specifying test function x^2 """
#Test function
def my_function(x):
    f = x^2
    return f

#Finding derivative
deriv(my_function)


#Optimization Function
""" Function using Newton's method to optimize """
def optimize(x_0, fx, e):
    
    fx_p = deriv(fx, x_0, e)
    fx_p_p = deriv(fx_p, x_0, e)

    x_t = x_0 - fx_p/fx_p_p

    #While the differnce is small
    while x_t - x_t_1 < 0.1:
        
        #Calculating first and second deriv
        fx_p = deriv(fx)
        fx_p_p = deriv(fx_p)

        #Updated value
        x_t_1 = x_t - fx_p/fx_p_p

    #Returning value of x that optimizes f(x)
    return x_t_1


#Running function with x_0 as 5, function as my_function (x^2), and 0.0001 as error (epsilon)
optimize(5, my_function, 0.0001)

help(optimize)


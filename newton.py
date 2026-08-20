""" This code uses the Newton method to optimize any inputted function f(x). Functions in the code below include deriv, which finds the derivative of any function, my_function, which is the specified function x^2, and optimize, which is the core optimizing function."""


#Derivative function
""" function returning the derivative of an input function """
def deriv(function, x, e):
    derivative = (function(x + e) - function(x)) / e
    return derivative


""" Function specifying test function x^2 """
#Test function
def my_function(x):
    return x**2


#Optimization Function
""" Function using Newton's method to optimize """
def optimize(x_0, fx):

    if not isinstance(x_0, (int, float)):
        raise TypeError("`x0` must be numeric")

    e = 1e-8
    tol = 1e-16
    x = x_0
    #While the differnce is small
    while True:

     
        fx_p = deriv(fx, x, e)
        
        def first_derivative(x):
            return deriv(fx, x, e)
        
        # Second derivative
        fx_p_p = deriv(first_derivative, x, e)

        # Newton update
        x_new = x - fx_p / fx_p_p

        # Check if we've converged
        if abs(x_new - x) < tol:
            break

        # Update x
        x = x_new

    return {'x': x_new}
    
#Multivariate Newton's method

import numpy as np
from scipy.differentiate import derivative, jacobian, hessian

""" Multivariate Newton's method for optimization """
def multi_newt(fx, x0):
    xt = np.array(x0, dtype=float)

    while True:
        f = fx(xt)
        J = jacobian(fx, xt).df

        delta = np.linalg.solve(J, f_val)

        xt_1 = xt - delta

        if np.linalg.norm(xt_1 - xt) < 1e-8:
            return xt_1

        xt = xt_1

multi_new(my_function, 1)





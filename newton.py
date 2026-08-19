
#Derivative function
def deriv(function, x, e):
    
    derivative = (function(x + e) - function(x))/e
    
    return derivative



#Test function
def my_function(x):
    f = x^2
    return f

#Finding derivative
deriv(my_function)


#Optimization Function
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

    return x_t_1


optimize(5, my_function, 0.0001)


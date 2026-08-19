import pytest
import numpy as np
import math

import newton

## Important: structure of tests assumes a dictionary with an 'x'
## key as the output. 

def test_basic_function():
    assert np.isclose(newton.optimize(2.95, np.cos)['x'], math.pi)

def test_bad_input():
    with pytest.raises(TypeError):   
        newton.optimize(np.cos, 2.95)
    ## Ideally, our function would raise the exception with a useful message.
    with pytest.raises(TypeError, match='`x0` must be numeric'):
        newton.optimize(np.cos, 2.95)

def test_diff_start():
    starting_values = [2.0, 3.0]

    for x_0 in starting_values:
        result = newton.optimize(x_0, np.cos)
        assert np.isclose(result['x'], math.pi)

def test_different_function():
    f = lambda x: x**2 - 4

    result = newton.optimize(3.0, f)

    assert np.isclose(result['x'], 2.0)

## How to check that a warning is (correctly) emitted:
## def test_warning():
##    with pytest.warns(UserWarning, match='greater'):
##        newton.optimize(...., ....)



import numpy as np

def sigmoid(x):
    """
    Vectorized sigmoid function.
    """
    # Write code here
    x_arr = np.array(x)

    e = np.exp(-x_arr)
    
    return 1/(1+e)
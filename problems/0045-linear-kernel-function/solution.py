import numpy as np

def kernel_function(x1, x2):
    s=0
    for i in range(len(x1)):
        s+= x1[i]*x2[i]
    # Your code here
    return s
    pass

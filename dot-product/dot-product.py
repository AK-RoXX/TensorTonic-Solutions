def dot_product(x: list, y: list) -> float:
    return sum(a * b for a, b in zip(x, y))
    
''''
def dot_product(x: list, y: list) -> float:
    return float(np.sum(np.asarray(x) * np.asarray(y)))
'''

'''
import numpy as np

def dot_product(x: list, y: list) -> float:
    return float(np.dot(x, y))
'''

'''
import numpy as np

def dot_product(x: list, y: list) -> float:
    """
    Returns the dot product as a float.
    """

    x_a = np.asarray(x, dtype=float)
    y_a = np.asarray(y, dtype=float)

    dp = 0.0
    
    for i, j in zip(x_a, y_a):
        dp += i * j

    return dp
'''    
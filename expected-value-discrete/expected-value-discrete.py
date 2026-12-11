import numpy as np

def expected_value_discrete(x: list, p: list) -> float:
    """
    Returns the expected value as a Python float.
    """
    E = 0

    x = np.array(x, dtype=float)
    p = np.array(p, dtype=float)
    
    for i in range(len(x)):
        E = E + x[i] * p[i]

    return E
    
        
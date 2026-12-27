import numpy as np

def clip_gradients(g: list, max_norm: float) -> np.ndarray:

    g = np.array(g, dtype=float)

    # calculate sum of squares
    sum_sq = 0
    for x in g.flatten():
        sum_sq += x * x

    # calculate L2 norm
    norm = sum_sq ** 0.5

    # clip if norm exceeds max_norm
    if norm > max_norm:
        scale = max_norm / norm
        g = g * scale

    return g
'''
import numpy as np

def clip_gradients(g: list, max_norm: float) -> np.ndarray:
    """
    Returns a NumPy array with the same shape as g.
    """
    g = np.array(g, dtype=float)

    norm = np.linalg.norm(g)

    if norm > max_norm:
        g = g * (max_norm / norm)

    return g
'''
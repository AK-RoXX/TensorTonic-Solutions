def cosine_similarity(a: list, b: list) -> float:
    """
    Returns the cosine similarity as a Python float.
    """
    dot_product = 0
    sum_a = 0
    sum_b = 0

    for i in range(len(a)):
        dot_product += a[i] * b[i]
        sum_a += a[i] * a[i]
        sum_b += b[i] * b[i]

    # handle zero vectors
    if sum_a == 0 or sum_b == 0:
        return 0.0

    # calculate square roots using ** 0.5
    norm_a = sum_a ** 0.5
    norm_b = sum_b ** 0.5

    return float(dot_product / (norm_a * norm_b))

'''
import numpy as np

def cosine_similarity(a: list, b: list) -> float:
    """
    Returns the cosine similarity as a Python float.
    """
    a = np.array(a)
    b = np.array(b)

    dot_product = np.dot(a, b)

    norm_a = np.linalg.norm(a)
    norm_b = np.linalg.norm(b)

    # handle zero vectors
    if norm_a == 0 or norm_b == 0:
        return 0.0

    return float(dot_product / (norm_a * norm_b))
'''


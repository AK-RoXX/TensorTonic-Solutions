import numpy as np

def matrix_transpose(A: list) -> np.ndarray:
    """
    Returns the transposed matrix as a NumPy array.
    """

    B = [[0 for j in range(len(A))] for i in range(len(A[0]))]

    for i in range(len(A[0])):
        for j in range(len(A)):
            B[i][j] = A[j][i]

    return np.array(B)

    

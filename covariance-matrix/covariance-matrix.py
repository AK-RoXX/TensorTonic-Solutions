import numpy as np

def covariance_matrix(X: list) -> np.ndarray:
    """
    Returns the covariance matrix as a NumPy array.
    """
    #  X - np.mean(X, axis=0)

    x_arr = np.asarray(X, dtype=float)

    x_arr = x_arr - np.mean(x_arr, axis=0)

    cov = (x_arr.T @ x_arr) / (x_arr.shape[0] - 1)

    return cov
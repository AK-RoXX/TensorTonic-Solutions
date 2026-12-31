import numpy as np

def covariance_matrix(X: list) -> np.ndarray:
    """
    Returns the covariance matrix as a NumPy array.
    """
    x = np.asarray(X, dtype=float)
    
    x = x - np.mean(x, axis=0)
    
    return (x.T @ x) / (x.shape[0] - 1)
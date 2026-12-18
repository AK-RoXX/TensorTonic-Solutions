import numpy as np

def ridge_regression(X: list, y: list, lam: float) -> list:
    """
    Returns the ridge-regression weight vector.
    """
    X = np.array(X, dtype=float)
    y = np.array(y, dtype=float)

    # Find the number of features
    n_features = X.shape[1]

    # Create the identity matrix
    I = np.eye(n_features)

    '''
    eg. n_features = 2
    then identity matrix
    1 0
    0 1
    
    '''

    # Transpose
    A = X.T @ X + lam * I
    b = X.T @ y

    # Aw = b -> gives value of 'w'
    w = np.linalg.solve(A, b)

    return w.tolist()

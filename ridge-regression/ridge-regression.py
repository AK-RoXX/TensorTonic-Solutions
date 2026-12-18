import numpy as np

def ridge_regression(X: list, y: list, lam: float) -> list:
    """
    Returns the ridge-regression weight vector.
    """
    X = np.array(X, dtype=float)
    y = np.array(y, dtype=float)

    n_features = X.shape[1]

    I = np.eye(n_features)

    A = X.T @ X + lam * I
    b = X.T @ y

    w = np.linalg.solve(A, b)

    return w.tolist()

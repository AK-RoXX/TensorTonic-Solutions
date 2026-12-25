import numpy as np

def gini_impurity(y_left: list, y_right: list) -> float:
    """
    Returns the weighted Gini impurity as a float.
    """

    def gini(y):
        if len(y) == 0:
            return 0.0

        _, counts = np.unique(y, return_counts=True)
        probabilities = counts / len(y)

        return 1.0 - np.sum(probabilities ** 2)

    n_left = len(y_left)
    n_right = len(y_right)
    total = n_left + n_right

    if total == 0:
        return 0.0

    weighted_gini = (
        (n_left / total) * gini(y_left) + (n_right / total) * gini(y_right)
    )

    return float(weighted_gini)

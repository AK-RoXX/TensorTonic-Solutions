import numpy as np

def information_gain(y: list, split_mask: list) -> float:
    """
    Returns the information gain as a float.
    """
    y_arr = np.asarray(y)
    mask = np.asarray(split_mask)

    def entropy(labels):
        unique_labels, counts = np.unique(labels, return_counts=True)
        
        pi = counts / counts.sum()
        H = -np.sum(pi * np.log2(pi))
        
        return H

    left = y_arr[mask]
    right = y_arr[~mask] 

    if len(left) == 0 or len(right) == 0:
        return 0.0

    parent_entropy = entropy(y_arr)

    left_entropy = entropy(left)
    right_entropy = entropy(right)

    left_weight = len(left) / len(y_arr)
    right_weight = len(right) / len(y_arr)

    child_entropy = left_weight * left_entropy + right_weight * right_entropy

    gain = parent_entropy - child_entropy

    return gain
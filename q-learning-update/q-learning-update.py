import numpy as np

def q_learning_update(Q: list, s: int, a: int, r: float, s_next: int, alpha: float, gamma: float) -> np.ndarray:
    """
    Returns a NumPy array with the same shape as Q.
    """
    q_table = np.array(Q, dtype=float).copy()

    target = r + gamma * np.max(q_table[s_next])

    q_table[s, a] += alpha * (target - q_table[s, a])

    return q_table

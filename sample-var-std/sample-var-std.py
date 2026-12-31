import numpy as np

def sample_var_std(x: list) -> dict:
    """
    Returns a dictionary with variance and standard_deviation.
    """
    x_arr = np.asarray(x, dtype=float)
    n = len(x_arr)

    x_bar = np.mean(x_arr)
    sigma_var = 0

    for i in x_arr:
        sigma_var += (i - x_bar) ** 2

    sample_variance = sigma_var / (n - 1)
    standard_deviation = np.sqrt(sample_variance)

    return {
        "variance": float(sample_variance),
        "standard_deviation": float(standard_deviation)
    }

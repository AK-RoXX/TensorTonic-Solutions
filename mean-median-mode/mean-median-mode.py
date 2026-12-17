from collections import Counter
import numpy as np

def mean_median_mode(x: list) -> dict:
    """
    Returns a dictionary with mean, median, and mode.
    """
    
    # Mean
    mean = np.mean(x)

    # Median
    median = np.median(x)
    
    # Mode
    counts = Counter(x)
    max_count = max(counts.values())

    mode = min(
        key for key, count in counts.items()
        if count == max_count
    )

    return {
        "mean": float(mean),
        "median": float(median),
        "mode": float(mode)
    }

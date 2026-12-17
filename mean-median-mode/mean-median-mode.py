from collections import Counter

def mean_median_mode(x: list) -> dict:
    # Mean
    mean = sum(x) / len(x)

    # Median
    sorted_x = sorted(x)
    n = len(x)

    if n % 2 == 0:
        median = (sorted_x[n // 2 - 1] + sorted_x[n // 2]) / 2
    else:
        median = sorted_x[n // 2]

    # Mode
    counts = Counter(x)
    max_count = max(counts.values())

    mode = min(k for k, v in counts.items() if v == max_count)

    return {
        "mean": mean,
        "median": median,
        "mode": mode
    }

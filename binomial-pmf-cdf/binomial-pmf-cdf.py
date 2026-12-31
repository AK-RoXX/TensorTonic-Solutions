import math

def binomial_pmf_cdf(n: int, p: float, k: int) -> dict:
    """
    Returns a dictionary with pmf and cdf.
    """
    # PMF: P(X = k)
    pmf = math.comb(n, k) * (p ** k) * ((1 - p) ** (n - k)) if 0 <= k <= n else 0.0

    # CDF: P(X <= k)
    cdf = sum(
        math.comb(n, i) * (p ** i) * ((1 - p) ** (n - i))
        for i in range(min(k, n) + 1)
    ) if k >= 0 else 0.0

    return {
        "pmf": pmf,
        "cdf": cdf
    }

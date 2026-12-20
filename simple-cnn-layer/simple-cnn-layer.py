import numpy as np

def conv2d(x: list, W: list, b: list) -> np.ndarray:
    x = np.asarray(x, dtype=float)
    W = np.asarray(W, dtype=float)
    b = np.asarray(b, dtype=float)

    # Get dimensions
    batch, channels, height, width = x.shape
    filters, _, kh, kw = W.shape

    # Calculate output dimensions
    out_h = height - kh + 1
    out_w = width - kw + 1

    # Initialize output
    output = np.zeros((batch, filters, out_h, out_w))

    # Iterate over batches
    for n in range(batch):
        # Iterate over filters
        for f in range(filters):
            # Slide filter vertically
            for i in range(out_h):
                # Slide filter horizontally
                for j in range(out_w):
                    # Extract input region
                    region = x[n, :, i:i+kh, j:j+kw]

                    # Multiply, sum, and add bias
                    output[n, f, i, j] = np.sum(region * W[f]) + b[f]

    return output
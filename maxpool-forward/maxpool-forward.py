def maxpool_forward(X: list, pool_size: int, stride: int) -> list:
    """
    Returns the maximum value from every pooling window.
    """

    rows = len(X)
    cols = len(X[0])

    out_rows = (rows - pool_size) // stride + 1
    out_cols = (cols - pool_size) // stride + 1

    output = []

    for i in range(out_rows):
        output_row = []

        for j in range(out_cols):

            max_val = X[i * stride][j * stride]

            for a in range(pool_size):
                for b in range(pool_size):

                    val = X[i * stride + a][j * stride + b]

                    max_val = max(max_val, val)

            output_row.append(max_val)

        output.append(output_row)

    return output
def maxpool_forward(X: list, pool_size: int, stride: int) -> list:
    """
    Returns the maximum value from every pooling window.
    """

    # Get the number of rows and columns in input matrix
    rows = len(X)
    cols = len(X[0])

    # Calculate output matrix dimensions
    out_rows = (rows - pool_size) // stride + 1
    out_cols = (cols - pool_size) // stride + 1

    # Store the final pooled output
    output = []

    # Move the pooling window vertically
    for i in range(out_rows):

        # Store values of the current output row
        output_row = []

        # Move the pooling window horizontally
        for j in range(out_cols):

            # Calculate the starting position of the pooling window
            start_row = i * stride
            start_col = j * stride

            # Initialize maximum with the first element of the window
            max_val = X[start_row][start_col]

            # Traverse every row inside the pooling window
            for a in range(pool_size):

                # Traverse every column inside the pooling window
                for b in range(pool_size):

                    # Get the current element inside the pooling window
                    val = X[start_row + a][start_col + b]

                    # Update maximum if current element is greater
                    max_val = max(max_val, val)

            # Add the maximum value to the current output row
            output_row.append(max_val)

        # Add the completed row to the final output matrix
        output.append(output_row)

    # Return the final max-pooled matrix
    return output
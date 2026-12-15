
def morphological_op(image: list, kernel: list, operation: str) -> list:
    """
    Perform erosion or dilation on a binary image.

    image: Binary image (2D list containing 0s and 1s)
    kernel: Structuring element (2D list containing 0s and 1s)
    operation: "erode" or "dilate"

    Returns:
        A new binary image with the same dimensions.
    """

    # Get the dimensions of the input image
    m = len(image)
    n = len(image[0])

    # Get the dimensions of the kernel
    kh = len(kernel)
    kw = len(kernel[0])

    # Calculate the center of the kernel.
    ph = kh // 2
    pw = kw // 2

    # Initialize the output image with zeros.
    # It will have the same dimensions as the input image.
    result = [[0] * n for _ in range(m)]

    # Visit every pixel in the input image
    for i in range(m):
        for j in range(n):

            # EROSION
            if operation == "erode":

                # Assume the output pixel is 1 initially.
                # It will become 0 if any active kernel position
                # overlaps with a 0 or goes outside the image.
                value = 1

                # Traverse every position in the kernel
                for ki in range(kh):
                    for kj in range(kw):

                        # Only consider kernel positions containing 1
                        if kernel[ki][kj] == 1:

                            # Map the kernel position to the image.
                            # Subtract the kernel center to align it
                            # with the current image pixel (i, j).
                            ni = i + ki - ph
                            nj = j + kj - pw

                            # Check whether the mapped position
                            # is outside the image or contains 0.
                            # Outside positions are treated as 0.
                            if (ni < 0 or ni >= m or
                                nj < 0 or nj >= n or
                                image[ni][nj] == 0):

                                # Erosion fails if even one active
                                # kernel position does not match 1.
                                value = 0
                                break

                    # No need to check more kernel rows
                    # once erosion has failed.
                    if value == 0:
                        break

            # DILATION
            elif operation == "dilate":

                # Assume the output pixel is 0 initially.
                # It becomes 1 if any active kernel position
                # overlaps with a 1 in the image.
                value = 0

                # Traverse every position in the kernel
                for ki in range(kh):
                    for kj in range(kw):

                        # Only consider kernel positions containing 1
                        if kernel[ki][kj] == 1:

                            # Map the kernel position to the image
                            ni = i + ki - ph
                            nj = j + kj - pw

                            # Check whether the mapped position
                            # is inside the image and contains 1.
                            if (0 <= ni < m and
                                0 <= nj < n and
                                image[ni][nj] == 1):

                                # Dilation succeeds if at least one
                                # active kernel position matches 1.
                                value = 1
                                break

                    # No need to check more kernel rows
                    # once dilation succeeds.
                    if value == 1:
                        break

            # Store the calculated pixel in the output image
            result[i][j] = value

    # Return the processed image
    return result

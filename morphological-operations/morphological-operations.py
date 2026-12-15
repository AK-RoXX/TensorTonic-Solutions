
def morphological_op(image: list, kernel: list, operation: str) -> list:
    """
    Returns the eroded or dilated binary image.
    """
    m, n = len(image), len(image[0])
    kh, kw = len(kernel), len(kernel[0])

    ph, pw = kh // 2, kw // 2

    result = [[0] * n for _ in range(m)]

    for i in range(m):
        for j in range(n):

            if operation == "erode":
                value = 1

                for ki in range(kh):
                    for kj in range(kw):
                        if kernel[ki][kj] == 1:
                            ni = i + ki - ph
                            nj = j + kj - pw

                            # Zero-padding
                            if (ni < 0 or ni >= m or
                                nj < 0 or nj >= n or
                                image[ni][nj] == 0):
                                value = 0
                                break
                    if value == 0:
                        break

            elif operation == "dilate":
                value = 0

                for ki in range(kh):
                    for kj in range(kw):
                        if kernel[ki][kj] == 1:
                            ni = i + ki - ph
                            nj = j + kj - pw

                            if (0 <= ni < m and
                                0 <= nj < n and
                                image[ni][nj] == 1):
                                value = 1
                                break
                    if value == 1:
                        break

            result[i][j] = value

    return result

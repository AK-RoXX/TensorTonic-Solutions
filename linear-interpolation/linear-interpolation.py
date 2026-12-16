
def linear_interpolation(values: list) -> list:
    """
    Returns a copy with every missing value interpolated.
    """

    # copy so the original list remains unchanged
    new_list = values.copy()

    i = 0

    while i < len(new_list):

        # If the current value is not missing, move to the next index
        if new_list[i] is not None:
            i += 1
            continue

        # Store the starting index of the missing sequence
        start = i

        # Use another pointer to find the next available value
        j = i

        # Move j forward until a non-None value is found
        while new_list[j] is None:
            j += 1

        # Get the known values on both sides of the missing sequence
        left = new_list[start - 1]
        right = new_list[j]

        # Calculate the equal increment between consecutive values
        step = (right - left) / (j - start + 1)

        # Fill all missing positions using linear interpolation
        while start < j:
            left += step
            new_list[start] = left
            start += 1

        # Move the main pointer to the next known value
        i = j

    # Return the interpolated copy
    return new_list

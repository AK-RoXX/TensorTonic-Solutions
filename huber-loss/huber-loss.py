import numpy as np

def huber_loss(y_true: list, y_pred: list, delta: float = 1.0) -> float:
    """
    Calculates the mean Huber loss between actual and predicted values.
    
    Parameters:
        y_true: Actual target values.
        y_pred: Predicted target values.
        delta: Threshold separating quadratic and linear loss.

    Returns:
        Mean Huber loss as a float.
    """

    y = np.asarray(y_true, dtype=float)
    y_cap = np.asarray(y_pred, dtype=float)

    # total loss
    loss = 0.0

    for i, j in zip(y.flat, y_cap.flat):

        error = abs(j - i)

        # quadratic loss for smaller errors
        if error <= delta:
            loss += 0.5 * error ** 2

        # linear loss for larger errors
        else:
            loss += delta * error - 0.5 * delta ** 2

    return float(loss / y.size)

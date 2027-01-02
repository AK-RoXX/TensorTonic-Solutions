import numpy as np

def confusion_matrix_norm(y_true: list, y_pred: list, num_classes: int | None = None, normalize: str = "none") -> np.ndarray:
    """
    Returns the confusion matrix as a NumPy array.
    """
    if num_classes is None:
        num_classes = max(max(y_true), max(y_pred)) + 1

    confusion_matrix = np.zeros((num_classes, num_classes), dtype=int)

    for actual, predicted in zip(y_true, y_pred):
        confusion_matrix[actual, predicted] += 1

    if normalize == "true":
        row_sums = np.sum(confusion_matrix, axis=1, keepdims=True)
        confusion_matrix = confusion_matrix / row_sums
        
    if normalize == "pred":
        col_sums = np.sum(confusion_matrix, axis=0, keepdims=True)
        confusion_matrix = confusion_matrix / col_sums
        
    if normalize == "all":
        total_sum = np.sum(confusion_matrix)
        confusion_matrix = confusion_matrix / total_sum

    return confusion_matrix

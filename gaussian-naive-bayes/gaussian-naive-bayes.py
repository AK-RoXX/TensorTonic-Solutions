import math
import numpy as np

def gaussian_naive_bayes(X_train: list, y_train: list, X_test: list) -> list:
    """
    Returns a predicted class label for every test sample.
    """

    X_train = np.array(X_train, dtype=float)
    y_train = np.array(y_train, dtype=int)
    X_test = np.array(X_test, dtype=float)

    classes = np.unique(y_train)

    # Training phase: calculate statistics for every class
    class_stats = {}

    for c in classes:
        X_c = X_train[y_train == c]

        prior = len(X_c) / len(X_train)
        mean = np.mean(X_c, axis=0)
        var = np.var(X_c, axis=0) + 1e-9

        class_stats[c] = (prior, mean, var)

    # Prediction phase
    predictions = []

    for x in X_test:
        best_class = None
        best_score = float('-inf')

        for c in classes:
            prior, mean, var = class_stats[c]

            # Log prior
            score = math.log(prior)

            # Gaussian log likelihood for each feature
            for j in range(len(x)):
                score += (
                    -0.5 * math.log(2 * math.pi * var[j])
                    - ((x[j] - mean[j]) ** 2) / (2 * var[j])
                )

            if score > best_score:
                best_score = score
                best_class = c

        predictions.append(int(best_class))

    return predictions

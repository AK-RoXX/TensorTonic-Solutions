def decision_tree_split(X: list, y: list) -> list:
    """
    Returns the best feature index and threshold
    using Gini impurity.
    """

    n = len(y)
    n_features = len(X[0])

    # Function to calculate Gini impurity
    def gini(labels):
        total = len(labels)

        if total == 0:
            return 0

        counts = {}

        # Count occurrences of each class
        for label in labels:
            counts[label] = counts.get(label, 0) + 1

        # Gini = 1 - sum(probability^2)
        impurity = 1.0

        for count in counts.values():
            probability = count / total
            impurity -= probability ** 2

        return impurity

    # Calculate impurity of the parent node
    parent_gini = gini(y)

    best_gain = float('-inf')
    best_feature = -1
    best_threshold = 0

    # Try every feature
    for feature in range(n_features):

        # Get sorted unique values of this feature
        values = sorted(set(row[feature] for row in X))

        # Generate thresholds between consecutive values
        for i in range(len(values) - 1):

            threshold = (values[i] + values[i + 1]) / 2

            left_labels = []
            right_labels = []

            # Divide samples into left and right groups
            for j in range(n):
                if X[j][feature] <= threshold:
                    left_labels.append(y[j])
                else:
                    right_labels.append(y[j])

            # Calculate weighted Gini impurity
            left_weight = len(left_labels) / n
            right_weight = len(right_labels) / n

            split_gini = (
                left_weight * gini(left_labels)
                + right_weight * gini(right_labels)
            )

            # Information gain
            gain = parent_gini - split_gini

            # Update the best split
            # Strict comparison preserves tie-breaking:
            # smallest feature index, then smallest threshold.
            if gain > best_gain:
                best_gain = gain
                best_feature = feature
                best_threshold = threshold

    return [best_feature, best_threshold]

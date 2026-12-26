
import numpy as np

def kfold_split(N: int, k: int, shuffle: bool = True, seed: int = 0) -> list:
    """
    Returns a list of dictionaries with train_idx and val_idx.
    """
    indices = np.arange(N)

    # Shuffle indices if required
    if shuffle:
        rng = np.random.default_rng(seed)
        indices = rng.permutation(indices)

    # Divide indices into k balanced folds
    folds = np.array_split(indices, k)

    result = []

    for i in range(k):
        val_idx = folds[i]

        # Combine all folds except the validation fold
        train_idx = np.concatenate(folds[:i] + folds[i+1:])

        result.append({
            "train_idx": train_idx,
            "val_idx": val_idx
        })

    return result

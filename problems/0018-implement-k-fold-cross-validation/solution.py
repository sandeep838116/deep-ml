from typing import List, Optional, Tuple
import numpy as np


def k_fold_cross_validation(
    n_samples: int,
    k: int = 5,
    shuffle: bool = True,
    random_seed: Optional[int] = None,
) -> List[Tuple[List[int], List[int]]]:
    """
    Generate train/test index splits for k-fold cross-validation.

    Args:
        n_samples: Total number of samples in the dataset
        k: Number of folds (default 5)
        shuffle: Whether to shuffle indices before splitting (default True)
        random_seed: Optional seed; if None, respects np.random.seed state

    Returns:
        List of (train_indices, test_indices) tuples
    """
    if k < 2 or k > n_samples:
        raise ValueError("k must be between 2 and n_samples.")

    indices = np.arange(n_samples)

    if shuffle:
        if random_seed is not None:
            rng = np.random.default_rng(random_seed)
            indices = rng.permutation(indices)
        else:
            indices = np.random.permutation(indices)

    folds = np.array_split(indices, k)

    splits: List[Tuple[List[int], List[int]]] = []
    for fold_idx in range(k):
        test_indices = folds[fold_idx].tolist()
        train_indices = np.concatenate(
            [folds[i] for i in range(k) if i != fold_idx]
        ).tolist()
        splits.append((train_indices, test_indices))

    return splits
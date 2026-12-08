import numpy as np

def stratified_train_test_split(X, y, test_size, random_seed=None):
    """
    Split data into train and test sets while maintaining class proportions.
    
    Args:
        X: Feature matrix of shape (n_samples, n_features)
        y: Label vector of shape (n_samples,)
        test_size: Proportion of data for test set (0 < test_size < 1)
        random_seed: Random seed for reproducibility
    
    Returns:
        X_train, X_test, y_train, y_test
    """
    X = np.asarray(X)
    y = np.asarray(y)
    rng = np.random.default_rng(random_seed)

    train_indices =[]
    test_indices = []

    classes, counts = np.unique(y,return_counts=True)

    for cls,count in zip(classes,counts):
        cls_indices = np.flatnonzero(y == cls)
        shuffled_indices = rng.permutation(cls_indices)

        # Round to nearest integer, and ensure at least 1 test sample when possible
        n_test = int(np.floor(count * test_size))
        if count > 1:
            n_test = max(1, min(n_test, count - 1))
        else:
            n_test = 0

        test_indices.append(shuffled_indices[:n_test])
        train_indices.append(shuffled_indices[n_test:])

    # Shuffle combined train and test indices so classes aren't grouped in order
    final_train_idx = rng.permutation(np.concatenate(train_indices))
    final_test_idx = rng.permutation(np.concatenate(test_indices))

    return X[final_train_idx], X[final_test_idx], y[final_train_idx], y[final_test_idx]

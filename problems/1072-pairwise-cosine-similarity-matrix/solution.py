import numpy as np

def pairwise_cosine_similarity(X):
    # Your code here
    X = np.asarray(X, dtype=np.float64)
    norms = np.linalg.norm(X, axis=1, keepdims=True)

    # Replace 0 norms with 1.0 so zero rows stay [0.0, 0.0, ...] instead of NaN
    safe_norms = np.where(norms == 0, 1.0, norms)
    X_norm = X / safe_norms
    X_dot = X_norm@X_norm.T

    return (np.round(X_dot, 4) + 0.0).tolist()
import numpy as np

def diag(A: np.ndarray) -> np.ndarray:
    """Return the main diagonal of square matrix A."""
    res = [0 for _ in range(len(A))]

    for i in range(len(A)):
        res[i]=A[i][i]

    return res

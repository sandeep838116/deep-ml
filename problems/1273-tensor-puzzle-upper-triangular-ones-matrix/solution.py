import numpy as np

def triu_ones(n: int) -> np.ndarray:
    """n x n upper-triangular matrix of ones (including diagonal)."""
    res = np.zeros((n,n),dtype=float)

    for i in range(n):
        for j in range(n):
            if i<=j:
                res[i][j]=1.0
    return res
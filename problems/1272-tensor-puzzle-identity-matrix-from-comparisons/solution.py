import numpy as np

def eye(n: int) -> np.ndarray:
    """n x n identity matrix without np.eye."""
    res = np.zeros((n,n))

    for i in range(n):
        res[i][i]=1
    
    return res
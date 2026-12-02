import numpy as np

def compress(g: np.ndarray, v: np.ndarray) -> np.ndarray:
    """Pack v[g] into the front of a zero vector of length len(v)."""
    res = [ 0.0 for _ in range(len(g))]
    idx=0
    for i in range(len(g)):
        if g[i]==True:
            res[idx]=v[i]
            idx+=1

    return res
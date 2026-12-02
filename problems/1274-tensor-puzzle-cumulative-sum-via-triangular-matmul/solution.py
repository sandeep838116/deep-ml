import numpy as np

def cumsum(a: np.ndarray) -> np.ndarray:
    """Inclusive cumulative sum of 1-D array a without np.cumsum."""
    res = [0.0 for _ in range(len(a))]
    for i in range(len(a)):
        if i ==0:
            res[i]=a[0]
        else:
            res[i] = res[i-1]+a[i]

    return res

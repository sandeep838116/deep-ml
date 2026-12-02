import numpy as np

def diff(a: np.ndarray) -> np.ndarray:
    """out[0]=a[0]; out[i]=a[i]-a[i-1] for i>0."""
    res = [0.0 for _ in range(len(a))]
    for i in range(len(a)):
        if i ==0:
            res[i]=a[0]
        else:
            res[i]= a[i]-a[i-1]
    return res

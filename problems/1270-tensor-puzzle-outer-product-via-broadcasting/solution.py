import numpy as np

def outer(a: np.ndarray, b: np.ndarray) -> np.ndarray:
    """Outer product of 1-D arrays a and b via broadcasting."""
    # a[:, None] turns a from shape (2,) into (2, 1). Multiplying by b (shape (3,)) broadcasts both to (2, 3) in place.
    res = a[:,None]*b
    return res

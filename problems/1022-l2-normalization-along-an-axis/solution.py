import numpy as np
import math

def l2_normalize(x, axis: int = -1, eps: float = 1e-12) -> list:
    if hasattr(x, "tolist"):
        x = x.tolist()

    if len(x) == 0:
        return []

    # 1D list
    if not isinstance(x[0], list):
        norm = math.sqrt(sum(v * v for v in x))
        denom = max(norm, eps)
        return [v / denom for v in x]

    # 2D list, across rows (axis = 1 or -1)
    if axis in (-1, 1):
        return [l2_normalize(row, eps=eps) for row in x]

    # 2D list, down columns (axis = 0)
    if axis == 0:
        cols = zip(*x) # Transpose rows into columns
        norm_cols = [l2_normalize(list(col), eps=eps) for col in cols]
        return [list(row) for row in zip(*norm_cols)]   # Transpose back
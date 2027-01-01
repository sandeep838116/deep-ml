import numpy as np

def compute_norm(arr: np.ndarray, norm_type: str) -> float:
    if norm_type == "frobenius" and arr.ndim != 2:
        raise ValueError("Frobenius norm requires a 2D array.")
    if arr.ndim not in (1, 2):
        raise ValueError("Input array must be 1D or 2D.")
    if arr.size == 0:
        return 0.0

    flat = arr.ravel()

    if norm_type == "l1":
        total = 0.0
        for x in flat:
            total += abs(x)
        return float(total)

    elif norm_type in ("l2", "frobenius"):
        total = 0.0
        for x in flat:
            total += x * x
        return float(np.sqrt(total))

    elif norm_type == "linf":
        max_val = 0.0
        for x in flat:
            ax = abs(x)
            if ax > max_val:
                max_val = ax
        return float(max_val)

    else:
        raise ValueError(f"Unknown norm_type: {norm_type}")
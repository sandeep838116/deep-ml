import numpy as np

def compute_norm(arr: np.ndarray, norm_type: str) -> float:
    if norm_type == "frobenius" and arr.ndim != 2:
        raise ValueError("Frobenius norm requires a 2D array.")
    if arr.ndim not in (1, 2):
        raise ValueError("Input array must be 1D or 2D.")
    if arr.size == 0:
        return 0.0

    if norm_type == "l1":
        return float(np.sum(np.abs(arr)))
    elif norm_type in ("l2", "frobenius"):
        return float(np.sqrt(np.sum(arr ** 2)))
    elif norm_type == "linf":
        return float(np.max(np.abs(arr)))
    else:
        raise ValueError(f"Unknown norm_type: {norm_type}")
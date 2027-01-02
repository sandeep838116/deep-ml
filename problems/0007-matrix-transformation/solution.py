import numpy as np


def transform_matrix(
    A: list[list[int | float]],
    T: list[list[int | float]],
    S: list[list[int | float]],
) -> list[list[int | float]] | int:
  # Convert Python lists to NumPy arrays
  A_arr = np.array(A, dtype=float)
  T_arr = np.array(T, dtype=float)
  S_arr = np.array(S, dtype=float)

  if (
      A_arr.ndim != 2
      or T_arr.ndim != 2
      or S_arr.ndim != 2
      or T_arr.shape[0] != T_arr.shape[1]
      or S_arr.shape[0] != S_arr.shape[1]
  ):
    return -1

  if A_arr.shape[0] != T_arr.shape[0] or A_arr.shape[1] != S_arr.shape[0]:
    return -1

  tol = 1e-10
  if abs(np.linalg.det(T_arr)) < tol or abs(np.linalg.det(S_arr)) < tol:
    return -1

  result = np.linalg.solve(T_arr, A_arr @ S_arr)

  return result.tolist()

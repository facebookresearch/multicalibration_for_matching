import numpy as np
from numba import njit


@njit
def xover(arr: np.ndarray, cut: float) -> int:
    """Numba-compatible version of xover."""
    for i in range(arr.shape[0]):
        if arr[i] > cut:
            return i
    return -1

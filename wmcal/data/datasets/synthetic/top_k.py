# Copyright (c) Meta Platforms, Inc. and affiliates.
#
# This source code is licensed under the MIT license found in the
# LICENSE file in the root directory of this source tree.

from dataclasses import dataclass

import numpy as np
from numba import njit

from .base import SyntheticDataset, SyntheticDatasetConfig


@njit
def _top_k_ohe_numba(arr: np.ndarray, top_k: int) -> np.ndarray:
    """Numba-compiled top-k one-hot encoding."""
    d = arr.shape[-1]
    n = arr.size // d
    flat_arr = arr.reshape((n, d))
    result = np.zeros_like(arr)
    flat_res = result.reshape((n, d))
    used = np.zeros(d, dtype=np.int8)

    for i in range(n):
        used[:] = 0
        for _ in range(top_k):
            best_j = 0
            best_v = -np.inf
            for j in range(d):
                if not used[j]:
                    v = flat_arr[i, j]
                    if v > best_v:
                        best_v = v
                        best_j = j
            used[best_j] = 1
            flat_res[i, best_j] = 1.0

    return result


def top_k_ohe(arr: np.ndarray, top_k: int) -> np.ndarray:
    """Returns one-hot encoding of top k values of the last dimension.

    Args:
        arr: Array to encode.
        k: Number of top values to encode.

    Returns:
        One-hot encoding of top k values in arr. Same shape as arr.
    """
    assert top_k < arr.shape[-1], f"k must be less than {arr.shape[-1]}"
    return _top_k_ohe_numba(arr, top_k)


@dataclass
class TopKSyntheticDatasetConfig(SyntheticDatasetConfig):
    output_dim: int
    top_k: int = 1


class TopKSyntheticDataset(SyntheticDataset):
    def __init__(self, config: TopKSyntheticDatasetConfig):
        super().__init__(config)
        self.top_k = config.top_k
        self.output_dim = config.output_dim

    def scale(self) -> float:
        return float(self.top_k)

    def decision_function(self, y_pred: np.ndarray) -> np.ndarray:
        return top_k_ohe(y_pred, self.top_k)

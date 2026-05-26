# Copyright (c) Meta Platforms, Inc. and affiliates.
#
# This source code is licensed under the MIT license found in the
# LICENSE file in the root directory of this source tree.

from dataclasses import dataclass

import numpy as np
import rustworkx as rx

from .base import SyntheticDataset, SyntheticDatasetConfig


@dataclass
class CompleteGraphSyntheticDatasetConfig(SyntheticDatasetConfig):
    n_nodes: int


class CompleteGraphSyntheticDataset(SyntheticDataset):
    def __init__(self, config: CompleteGraphSyntheticDatasetConfig):
        super().__init__(config)
        self.n_nodes = config.n_nodes
        self.output_dim = self.n_nodes * (self.n_nodes - 1) // 2

        # Precompute edge index to (u, v) mapping for faster graph construction
        self._edge_endpoints: list[tuple[int, int]] = []
        for u in range(self.n_nodes):
            for v in range(u + 1, self.n_nodes):
                self._edge_endpoints.append((u, v))

    def scale(self) -> float:
        return float(self.n_nodes / 2)

    def decision_function(self, y_pred: np.ndarray) -> np.ndarray:
        """Apply maximum weight matching to graph predictions.

        Args:
            y_pred: (..., n_nodes * (n_nodes - 1) / 2) edge predictions

        Returns:
            One-hot encoding of selected edges in matching, same shape as input
        """
        n_nodes = self.n_nodes
        n_edges = y_pred.shape[-1]
        leading_shape = y_pred.shape[:-1]
        edge_endpoints = self._edge_endpoints

        # Flatten leading dimensions for iteration
        y_flat = y_pred.reshape(-1, n_edges)
        batch_size = y_flat.shape[0]

        ohe = np.zeros_like(y_flat)

        for i in range(batch_size):
            scores = y_flat[i]
            weighted_edges = [(u, v, float(scores[idx])) for idx, (u, v) in enumerate(edge_endpoints)]

            G = rx.PyGraph()
            G.add_nodes_from(range(n_nodes))
            G.extend_from_weighted_edge_list(weighted_edges)

            matching = rx.max_weight_matching(G, max_cardinality=False, weight_fn=lambda x: int(x * 1e6))

            for u, v in matching:
                if u > v:
                    u, v = v, u
                edge_idx = u * (2 * n_nodes - u - 1) // 2 + (v - u - 1)

                ohe[i, edge_idx] = 1.0

        return ohe.reshape(*leading_shape, n_edges)

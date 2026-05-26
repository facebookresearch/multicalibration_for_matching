# Copyright (c) Meta Platforms, Inc. and affiliates.
#
# This source code is licensed under the MIT license found in the
# LICENSE file in the root directory of this source tree.

from abc import ABC, abstractmethod
from dataclasses import dataclass
from typing import Dict, Tuple, Type

import numpy as np


@dataclass
class DatasetConfig:
    test_size: int
    predictor_size: int


class Dataset(ABC):
    def __init__(self, config: DatasetConfig):
        self.config = config

    def load_test(self) -> Tuple[np.ndarray, np.ndarray]:
        raise NotImplementedError

    def load_predictor(self) -> Tuple[np.ndarray, np.ndarray]:
        raise NotImplementedError

    def load_calibrator(self) -> Tuple[np.ndarray, np.ndarray]:
        raise NotImplementedError

    def decision_function(self, y_pred: np.ndarray) -> np.ndarray:
        """Default decision function: top-k one-hot encoding.

        Args:
            y_pred: Predicted values.

        Returns:
            One-hot encoding of top-k values.
        """
        raise NotImplementedError

    @abstractmethod
    def scale(self) -> float:
        raise NotImplementedError("Scale method not implemented")


class DatasetRegistry:
    _datasets: Dict[str, Type[Dataset]] = {}
    _configs: Dict[str, Type[DatasetConfig]] = {}

    @classmethod
    def register(
        cls,
        config_class: Type[DatasetConfig],
        dataset_class: Type[Dataset],
    ):
        dataset_type = dataset_class.__name__
        cls._configs[dataset_type] = config_class
        cls._datasets[dataset_type] = dataset_class

    @classmethod
    def get(cls, dataset_type: str) -> Type[Dataset]:
        if dataset_type not in cls._datasets:
            raise ValueError(f"Dataset type '{dataset_type}' not found. Available types: {list(cls._datasets.keys())}")
        return cls._datasets[dataset_type]

    @classmethod
    def get_by_config(cls, config: DatasetConfig) -> Type[Dataset]:
        config_class = type(config)
        for type_name, cfg_cls in cls._configs.items():
            if cfg_cls is config_class:
                return cls._datasets[type_name]
        raise ValueError(
            f"Dataset config type '{config_class.__name__}' not found. "
            f"Available config types: {[c.__name__ for c in cls._configs.values()]}"
        )


def register_dataset(
    config_class: Type[DatasetConfig],
    dataset_class: Type[Dataset],
):
    DatasetRegistry.register(config_class, dataset_class)


def build_dataset(config: DatasetConfig) -> Dataset:
    """Build a dataset from its config."""
    dataset_class = DatasetRegistry.get_by_config(config)
    return dataset_class(config)


__all__ = [
    "DatasetConfig",
    "Dataset",
    "DatasetRegistry",
    "register_dataset",
    "build_dataset",
    "SyntheticDatasetConfig",
    "SyntheticDataset",
    "TopKSyntheticDatasetConfig",
    "TopKSyntheticDataset",
    "CompleteGraphSyntheticDatasetConfig",
    "CompleteGraphSyntheticDataset",
]

from .synthetic import (
    CompleteGraphSyntheticDataset,
    CompleteGraphSyntheticDatasetConfig,
    SyntheticDataset,
    SyntheticDatasetConfig,
    TopKSyntheticDataset,
    TopKSyntheticDatasetConfig,
)

register_dataset(TopKSyntheticDatasetConfig, TopKSyntheticDataset)
register_dataset(CompleteGraphSyntheticDatasetConfig, CompleteGraphSyntheticDataset)

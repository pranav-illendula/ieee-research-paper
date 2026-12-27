"""Synthetic classifier model for workflow testing only."""

from dataclasses import dataclass


@dataclass
class SyntheticClassifier:
    feature_count: int
    classes: int

    def initialize(self) -> dict:
        return {"feature_count": self.feature_count, "classes": self.classes}

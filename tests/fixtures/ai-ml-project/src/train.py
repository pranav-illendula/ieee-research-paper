"""Synthetic training entry point. It intentionally contains no real training result."""

def prepare_training(feature_count: int) -> dict:
    return {"feature_count": feature_count, "epochs": 3}

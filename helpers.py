def clamp(value: float, low: float, high: float) -> float:
    """Limit value to the inclusive range [low, high]."""
    if low > high:
        raise ValueError("low must not exceed high")
    return max(low, min(value, high))
# trigger re-review

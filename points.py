"""Loyalty points."""


def points(amount):
    """One point for each full 10 spent."""
    return int(amount // 10)

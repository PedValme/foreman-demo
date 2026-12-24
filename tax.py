"""Sales tax."""


def with_tax(amount, rate):
    """`amount` plus `rate` percent."""
    return amount * (100 + rate) / 100

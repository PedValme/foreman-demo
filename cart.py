"""A tiny shopping cart with one bug, for trying Foreman.

`discount` is a percentage (10 means 10 %), but `total` treats it as a fraction, so a 10 % discount
on 100 gives -900 instead of 90. The test `test_discount_is_a_percentage` catches it.
"""


def total(prices, discount=0):
    """The sum of `prices`, less `discount` percent."""
    return sum(prices) * (100 - discount) / 100


def shipping(prices, free_from=50):
    """What shipping costs: 5, or nothing from `free_from`."""
    return 0 if sum(prices) >= free_from else 5


def count(prices):
    """How many items are in the cart."""
    return len(prices)


def is_empty(prices):
    """Whether the cart has no items."""
    return len(prices) == 0


def cheapest(prices):
    """The lowest price in the cart, or None when it is empty."""
    return min(prices, default=None)


def average(prices):
    """The average price, or 0 when the cart is empty."""
    return sum(prices) / len(prices) if prices else 0


def dearest(prices):
    """The highest price in the cart, or None when it is empty."""
    return max(prices, default=None)


def spread(prices):
    """The difference between the dearest and the cheapest price, or 0 when the cart is empty."""
    return max(prices) - min(prices) if prices else 0

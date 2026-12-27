"""What things cost, in cents."""

MENU = {
    "mocha": 420,
    "tea": 290,
    "espresso": 260,
    "water": 0,
}
EXTRA = {"small": 0, "medium": 60, "large": 120}


def price(drink: str, size: str = "small") -> int:
    """Return the price of one drink."""
    if size not in EXTRA:
        raise ValueError(f"Unknown size: {size}")
    return MENU[drink] + EXTRA[size]

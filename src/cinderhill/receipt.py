"""The receipt for the guest."""

from cinderhill.prices import price


def line(text: str, cents: int) -> str:
    return f"{text:<12}{cents / 100:>6.2f}"


def receipt(drinks: list[str]) -> str:
    lines = [line(drink.title(), price(drink)) for drink in drinks]
    lines.append(line("Total", sum(price(drink) for drink in drinks)))
    return "\n".join(lines)

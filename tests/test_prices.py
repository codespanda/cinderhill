import pytest

from cinderhill.prices import price


def test_small() -> None:
    assert price("tea") == 290


def test_large() -> None:
    assert price("tea", "large") == 410


def test_unknown_size() -> None:
    with pytest.raises(ValueError, match="huge"):
        price("tea", "huge")

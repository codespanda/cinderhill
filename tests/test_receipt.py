from cinderhill.receipt import receipt


def test_total() -> None:
    assert receipt(["tea", "espresso"]).endswith("5.50")

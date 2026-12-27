from pathlib import Path


def test_welcome() -> None:
    text = Path(__file__).with_name("welcome.txt").read_text(encoding="utf-8")
    assert text.strip().endswith("Café")

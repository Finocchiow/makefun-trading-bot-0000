"""Framed the Receipt at $58 - entry for the Funniest 3 AM Trading Bot Status Line bounty."""

from pathlib import Path

OPENING = "3:12 AM status: I panic-sold your coin at $41, "
MIDDLE = "bought it back at $58, and framed the receipt "
CLOSING = "so future you knows who did this."


def compose_text():
    # Three beats: the panic sell, the pricier buyback, the framed receipt.
    beats = [OPENING, MIDDLE, CLOSING]
    return "".join(beats)


def sanity_check(text):
    assert text.startswith("3:12 AM status:"), "status ping must open with the time"
    assert "$41" in text and "$58" in text, "both prices must be named"
    assert "framed the receipt" in text, "receipt punchline missing"
    assert "\n" not in text, "entry must be one line"
    assert len(text) < 140, "entry must stay under 140 characters"
    return text


def deliver(message):
    destination = Path("/output")
    destination.mkdir(parents=True, exist_ok=True)
    (destination / "entry.txt").write_text(message + "\n", encoding="utf-8")
    print(message)


if __name__ == "__main__":
    deliver(sanity_check(compose_text()))

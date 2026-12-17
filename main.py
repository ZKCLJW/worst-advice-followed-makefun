"""Emit the single confessional line this entry stakes its pot on."""

from pathlib import Path

CONFESSION = (
    "'Never apologize, always double down' — I tried it on my landlord; "
    "my security deposit now has a forwarding address of its own."
)


def main() -> None:
    target = Path("/output/entry.txt")
    if not target.parent.exists():
        target = Path("out/entry.txt")
        target.parent.mkdir(parents=True, exist_ok=True)
    assert 1 <= len(CONFESSION) <= 140
    target.write_text(CONFESSION, encoding="utf-8")


if __name__ == "__main__":
    main()

import os
from pathlib import Path

LINE = (
    "You bought kale like a new personality, then hid it behind "
    "the cake until it quietly became soup."
)


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    text = LINE.strip()
    if not 1 <= len(text) <= 280:
        raise ValueError("entry line must be 1 to 280 characters")
    target = out_dir / "entry.txt"
    target.write_text(text, encoding="utf-8")
    if target.read_text(encoding="utf-8") != text:
        raise RuntimeError("entry.txt read-back mismatch")


if __name__ == "__main__":
    main()

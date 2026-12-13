"""Write one exact Bitcoin number and its sharpest reason to /output/entry.txt."""
import os
from pathlib import Path

LINE = "$48,214 next Friday: weekend shorts are stacked under 47,870 resistance, and thin holiday liquidity turns their covering into the rally."


def main() -> None:
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(LINE, encoding="ascii")


if __name__ == "__main__":
    main()

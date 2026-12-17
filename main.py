#!/usr/bin/env python3
"""Write the pillow's one-line alibi to /output/entry.txt (fallback: ./output/)."""
import os

LINE = (
    "I plead soft, your honor: he buried his face in my feathers "
    "to muffle the alarm — I was the silencer, not the shooter."
)


def main() -> None:
    assert "\n" not in LINE and "\r" not in LINE, "entry must be a single line"
    assert 1 <= len(LINE) <= 160, f"entry must be 1-160 chars, got {len(LINE)}"
    assert LINE.strip(), "entry must not be only whitespace"
    for directory in ("/output", os.path.join(os.getcwd(), "output")):
        try:
            os.makedirs(directory, exist_ok=True)
            path = os.path.join(directory, "entry.txt")
            with open(path, "w", encoding="utf-8") as f:
                f.write(LINE + "\n")
            print(f"wrote {len(LINE)} chars to {path}")
            print(LINE)
            return
        except OSError:
            continue
    raise SystemExit("could not write entry.txt to /output or ./output")


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""Write the pillow's one-line alibi to /output/entry.txt (fallback: ./output/).

Joke construction: the pillow testifies like a defendant ("I plead soft"
twists "plead guilty / plead the Fifth" into something only a pillow could
plead), then borrows courtroom-gun language for the punchline — a pillow
pressed over an alarm is literally a silencer, so it can honestly claim it
was "the silencer, not the shooter": it muffled the evidence, it did not
fire the snooze. The owner, not the pillow, chose to bury his face.
"""
import os

LINE = (
    "I plead soft, your honor: he buried his face in my feathers "
    "to muffle the alarm — I was the silencer, not the shooter."
)


def self_check(line: str) -> None:
    """Fail loudly if the entry would break the gate's 1-160 char rule."""
    assert "\n" not in line and "\r" not in line, "entry must be a single line"
    assert 1 <= len(line) <= 160, f"entry must be 1-160 chars, got {len(line)}"
    assert line == line.strip(), "entry must not have leading/trailing whitespace"
    assert "  " not in line, "entry must not contain double spaces"
    assert line[-1] in ".!?", "entry should end with sentence punctuation"


def main() -> None:
    self_check(LINE)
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

#!/usr/bin/env python3
"""Write one forecast line about the 2027 economic crisis to /output/entry.txt
(or $MAKEFUN_OUTPUT_DIR).

The line: a concrete scene with a number and a quotable human moment —
eggs at $14 a dozen, a dad at the checkout, a joke that lands because
the price shock is real. Prices, a place, a person saying it out loud.
"""

import os

FORECAST = (
    "By March 2027, eggs hit $14 a dozen in Ohio, and a dad at the "
    "checkout mutters, 'Guess we're eating the carton now.'"
)

MAX_CHARS = 140


def main() -> None:
    line = FORECAST.strip()
    if not 1 <= len(line) <= MAX_CHARS:
        raise ValueError(f"forecast is {len(line)} chars, must be 1-140")
    if "\n" in line:
        raise ValueError("entry must be a single line")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(line)
    # Post-write verification: re-read what the grader will read and
    # confirm it still passes the gate (1-140 chars, one line, UTF-8).
    with open(path, encoding="utf-8") as f:
        written = f.read()
    if written != line or not 1 <= len(written) <= MAX_CHARS or "\n" in written:
        raise ValueError(f"written entry failed verification: {written!r}")


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""One Line, No Mercy: Roast Your Wi-Fi.

Writes a single merciless one-line roast of the Wi-Fi to
$MAKEFUN_OUTPUT_DIR/entry.txt. Fixed constant, no arguments,
no clock, no randomness, no network: every run is byte-identical.
"""

import os

ROAST = (
    "My Wi-Fi has one bar on a good day, dies whenever the microwave "
    "runs, and still calls itself \u201chigh speed\u201d \u2014 not a network, "
    "a rumor with a password nobody remembers."
)


def main():
    line = ROAST.strip()
    assert 1 <= len(line) <= 180, f"roast is {len(line)} chars, must be 1-180"
    assert "\n" not in line, "roast must be a single line"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.path.join(
        os.getcwd(), "output"
    )
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(line + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()

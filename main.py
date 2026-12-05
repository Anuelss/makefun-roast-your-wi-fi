#!/usr/bin/env python3
"""One Line, No Mercy: Roast Your Wi-Fi.

Entry: a single line (at most 180 characters) roasting my own Wi-Fi.
The roast: full bars, zero shame — it drops on every important call,
then reconnects the second I stop needing it, like a ghost with a grudge.

Writes the line to /output/entry.txt (pure stdlib).
"""

import os

LINE = (
    "My Wi-Fi has full bars and zero shame \u2014 it drops on every "
    "important call, then reconnects the second I stop needing it, "
    "like a ghost with a grudge."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    # Read back and verify: one line, within the 180-character gate.
    with open("/output/entry.txt", "r", encoding="utf-8") as f:
        written = f.read()
    assert written == LINE, f"entry.txt mismatch: {written!r}"
    assert "\n" not in written, "entry must be a single line"
    assert 1 <= len(written) <= 180, f"entry is {len(written)} chars"
    print(f"Wrote entry ({len(written)} chars): {written!r}")


if __name__ == "__main__":
    main()

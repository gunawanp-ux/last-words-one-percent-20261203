#!/usr/bin/env python3
"""Last Words at One Percent — make.fun one-liner entry.

Writes the phone battery's last words at 1% to /output/entry.txt,
enforcing the competition gate (max 200 characters).
"""

import os

LINE = "Tell my owner I died doing what I loved: 47 tabs open, one video buffering, and not a single charger in sight."

MAX_CHARS = 200

def main():
    assert 1 <= len(LINE) <= MAX_CHARS, f"line is {len(LINE)} chars, gate is 1-{MAX_CHARS}"
    assert LINE.strip(), "line must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    # Verify the round-trip: what the judge will read must be exactly the line.
    with open("/output/entry.txt", encoding="utf-8") as f:
        assert f.read() == LINE, "entry.txt content differs from LINE"
    print(f"Wrote {len(LINE)} characters to /output/entry.txt")

if __name__ == "__main__":
    main()

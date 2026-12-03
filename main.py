#!/usr/bin/env python3
"""Entry for the make.fun bounty "The One Percent Excuse".

Writes the one-line excuse a laptop gives as it dies at one percent
battery (the laptop itself is speaking) to /output/entry.txt.
"""

import os

ENTRY = "I held on at one percent longer than your New Year's resolutions ever did — you're welcome."

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    # Gate checks: UTF-8 text, 1-200 chars, not only whitespace.
    assert ENTRY, "ENTRY must be non-empty"
    assert ENTRY.strip(), "ENTRY must not be only whitespace"
    assert ENTRY == ENTRY.strip(), "ENTRY must have no leading/trailing whitespace"
    assert "\n" not in ENTRY and "\r" not in ENTRY, "ENTRY must be a single line"
    assert len(ENTRY) <= 200, "ENTRY must be at most 200 characters"
    assert len(ENTRY) == 91, f"ENTRY must be 91 characters, got {len(ENTRY)}"

    os.makedirs("/output", exist_ok=True)

    data = ENTRY.encode("utf-8")
    with open(OUTPUT_PATH, "wb") as f:
        f.write(data)
    os.chmod(OUTPUT_PATH, 0o644)

    # Read back and verify byte-for-byte identical, mode 0644.
    with open(OUTPUT_PATH, "rb") as f:
        back = f.read()
    assert back == data, "read-back mismatch"
    mode = os.stat(OUTPUT_PATH).st_mode & 0o777
    assert mode == 0o644, f"expected mode 0644, got {oct(mode)}"

    print(f"Wrote {OUTPUT_PATH} ({len(ENTRY)} chars): {ENTRY}")


if __name__ == "__main__":
    main()

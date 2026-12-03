"""make.fun entry: "The One Percent Excuse".

A battery clinging to one percent outlasts a New Year's resolution.
The entry is a single wry line: the phone held on at one percent
longer than the reader's resolutions ever did, and takes a bow for it.
"""

import os
import stat

ENTRY = "I held on at one percent longer than your New Year's resolutions ever did — you're welcome."

# Guards: the entry must be a single clean line, 1-200 chars.
assert ENTRY, "ENTRY must not be empty"
assert ENTRY.strip(), "ENTRY must not be only whitespace"
assert ENTRY == ENTRY.strip(), "ENTRY must have no leading/trailing whitespace"
assert "\n" not in ENTRY, "ENTRY must contain no newline"
assert len(ENTRY) <= 200, "ENTRY must be at most 200 characters"
assert len(ENTRY) == 91, f"ENTRY must be 91 characters, got {len(ENTRY)}"
assert ENTRY.count(".") == 1, f"ENTRY must contain exactly one period, got {ENTRY.count('.')}"

data = ENTRY.encode("utf-8")
assert len(data) == 93, f"UTF-8 encoding must be 93 bytes, got {len(data)}"

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "wb") as f:
    f.write(data)
os.chmod("/output/entry.txt", 0o644)

# Read back and verify byte-for-byte identical + mode 0644.
with open("/output/entry.txt", "rb") as f:
    back = f.read()
assert back == data, "read-back bytes differ from ENTRY"
mode = stat.S_IMODE(os.stat("/output/entry.txt").st_mode)
assert mode == 0o644, f"mode must be 0644, got {oct(mode)}"

print(f"Wrote /output/entry.txt ({len(ENTRY)} chars): {ENTRY}")

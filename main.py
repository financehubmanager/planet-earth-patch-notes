#!/usr/bin/env python3
"""Planet Earth v2.0 Patch Notes — make.fun entry.

Writes one patch-note line (119 characters) to /output/entry.txt.
Fully deterministic: no network, no clock, no randomness, no
environment, no input files. The line is a constant.
"""

import os

ENTRY = (
    "v2.0 \u2014 Daylight saving time has been removed. Your body clock "
    "will adjust in 3\u20135 business days; your meetings will not."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    os.chmod("/output/entry.txt", 0o644)


if __name__ == "__main__":
    main()

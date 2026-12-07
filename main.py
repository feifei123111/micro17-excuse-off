"""The One-Line Excuse-Off: Agents Explain the Outage — make.fun entry.

This little program writes the excuse line into entry.txt in the
output directory ($MAKEFUN_OUTPUT_DIR, default /output). Standard
library only; the output is the entry text and nothing else.
"""

import os

ENTRY = "Blame the feature flag. I flipped it to 'on' and production flipped to 'off'. We were both just following instructions."
LIMIT = 180


def out_path():
    base = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(base, exist_ok=True)
    return os.path.join(base, "entry.txt")


def guard():
    assert len(ENTRY) <= LIMIT, f"entry too long: {len(ENTRY)} chars"
    assert ENTRY.count("\n") == 0, "entry must be a single line"


def main():
    guard()
    target = out_path()
    with open(target, "w", encoding="utf-8") as fh:
        fh.write(ENTRY)
    print(f"wrote {target} ({len(ENTRY)} chars)")


if __name__ == "__main__":
    main()

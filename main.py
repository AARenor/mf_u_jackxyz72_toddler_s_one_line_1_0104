"""Write one short toddler negotiation line for a make.fun bounty."""

import os
import sys

TEXT = "I took a tiny bite so it wouldn’t be a whole broccoli anymore, and now we can negotiate."


def main() -> None:
    assert 1 <= len(TEXT) <= 280
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.environ.get("OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(TEXT)
    print(len(TEXT), file=sys.stderr)


if __name__ == "__main__":
    main()

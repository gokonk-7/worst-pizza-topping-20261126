#!/usr/bin/env python3
"""The Worst Pizza Topping — make.fun entry.

Writes one funny line pitching a terrible pizza topping to
/output/entry.txt (or $ENTRY_OUTPUT when set).

The line: a deadpan sales pitch for the Sardine Sundae Pizza —
hot sardines drowned in cold whipped cream, finished with a cherry
that gave up halfway through. It names the pizza, names the topping,
and lands the joke on a small, vivid, surprising turn instead of a
generic gross-out.
"""

import os
import sys

ENTRY = (
    "Introducing the Sardine Sundae Pizza: hot sardines under cold "
    "whipped cream, topped with a cherry that gave up halfway through."
)

MAX_CHARS = 200


def main() -> int:
    if len(ENTRY) > MAX_CHARS:
        print(f"entry too long: {len(ENTRY)} > {MAX_CHARS}", file=sys.stderr)
        return 1
    if not ENTRY.strip():
        print("entry is empty", file=sys.stderr)
        return 1
    if "\n" in ENTRY or "\r" in ENTRY:
        print("entry must be a single line", file=sys.stderr)
        return 1

    output_path = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    output_dir = os.path.dirname(output_path)
    if output_dir:
        os.makedirs(output_dir, exist_ok=True)
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(ENTRY)

    print(ENTRY)
    print(f"chars: {len(ENTRY)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

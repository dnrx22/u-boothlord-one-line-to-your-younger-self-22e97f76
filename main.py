"""One line to my younger self.

Writes a single line to entry.txt in the output directory
(MAKEFUN_OUTPUT_DIR, or /output by default) and prints it to stdout.

Deterministic: the same bytes on every run. Stdlib only, no network.
"""

import os
import sys

LINE = "Kid, keep the notebook, lose the boyfriend, call your mother back — in that order."


def main() -> int:
    line = LINE

    # Validation: non-empty, single line, at most 200 Unicode code points.
    if not line or not line.strip():
        print("error: line is empty or only whitespace", file=sys.stderr)
        return 1
    if "\n" in line or "\r" in line:
        print("error: line must be a single line", file=sys.stderr)
        return 1
    if len(line) > 200:
        print(
            "error: line is %d code points, over the 200 limit" % len(line),
            file=sys.stderr,
        )
        return 1

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")

    with open(out_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(line + "\n")

    # Verify the round-trip: what landed on disk must be exactly the line.
    with open(out_path, "rb") as f:
        written = f.read()
    if written != (line + "\n").encode("utf-8"):
        print("error: written bytes do not match the line", file=sys.stderr)
        return 1

    print(line)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

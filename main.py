"""Write the one-line BTC call to /output/entry.txt.

Deterministic, offline, standard library only. The output directory
comes from MAKEFUN_OUTPUT_DIR (default /output) so the same script can
be checked locally in a temporary directory. Gate: one line, 1-160
characters, plain ASCII, no trailing newline in the written file.

Why this call: buyers trapped at the Dec 10 open of $50,432 sell the
rebound into the round $50,000 level, so Friday Dec 18 stalls just
under their breakeven at $49,640.
"""
import os
import sys

ENTRY = "BTC $49,640 on Fri Dec 18: buyers trapped at Dec 10's $50,432 open sell the rebound into $50,000, capping the cover rally just under their breakeven."
MAX_CHARS = 160


def main() -> int:
    entry = ENTRY.encode("ascii")
    # Fail loudly instead of writing anything if the gate is broken:
    # exactly one line, within 1-160 characters, no stray whitespace.
    if not 1 <= len(entry) <= MAX_CHARS:
        print(f"error: entry is {len(entry)} characters, gate is 1-{MAX_CHARS}", file=sys.stderr)
        return 1
    if b"\n" in entry or b"\r" in entry or entry != entry.strip():
        print("error: entry must be one line with no surrounding whitespace", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "wb") as fh:
        fh.write(entry)
    os.chmod(out_path, 0o644)
    print(ENTRY)
    return 0


if __name__ == "__main__":
    sys.exit(main())

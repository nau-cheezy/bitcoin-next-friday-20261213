"""Write the one-line BTC call to /output/entry.txt.

Deterministic, offline, standard library only. The output directory
comes from MAKEFUN_OUTPUT_DIR (default /output) so the same script can
be checked locally in a temporary directory. Gate: one line, 1-160
characters, plain ASCII, no trailing newline in the written file.

Why this call: buyers trapped at the Dec 10 open of $50,432 sell the
rebound into the round $50,000 level, so Friday Dec 18 stalls just
under their breakeven at $49,640.

How the line was chosen: eight variants were drafted across four
premises (trapped-buyer resistance at $50,000, short covering above
the Dec 12 close, a two-session floor near $46,940, and dip absorption
at the Dec 13 low), each scored against a nine-point checklist, and
the top three were paired head to head with the presentation order
flipped. The trapped-buyer line won both pairings in both orders
because it is the only one that names an actor with a reason to trade
at a specific level on the way up: Dec 10 buyers defending breakeven
just under $50,432. That mechanism, not a range or a direction, is
what pins the exact Friday print below $50,000. The number $49,640
sits close enough to the ceiling to express a real rebound, yet far
enough under it that the breakeven supply, not fresh demand, sets the
close. No conditional wording is used, so the call can be graded
against the actual Friday print without ambiguity.
"""
import os
import sys

ENTRY = "BTC $49,640 on Fri Dec 18: buyers trapped at Dec 10's $50,432 open sell the rebound into $50,000, capping the cover rally just under their breakeven."
MAX_CHARS = 160


def main() -> int:
    # Encode first: a non-ASCII character raises here, before any file
    # is touched, so a broken entry can never leave a partial output.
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

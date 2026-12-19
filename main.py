"""Pawn Ticket 771 — one-line umbrella excuse entry.

Writes exactly one funny line, in the umbrella's own voice, to
/output/entry.txt (falling back to ./output/entry.txt when /output
is not writable, e.g. a local run). Deterministic: same bytes on
every run, no network, no randomness, standard library only.
"""

import os

LINE = (
    "I didn't vanish, Lena \u2014 pawn ticket 771 in your coat pocket "
    "proves it: at 2:22 your cousin pawned me, still dripping, for bus "
    "fare and swore I'd 'be back Friday'; that was three Fridays ago."
)


def main() -> None:
    text = LINE + "\n"
    assert 1 <= len(LINE) <= 280
    assert "\n" not in LINE
    for target in ("/output/entry.txt", os.path.join("output", "entry.txt")):
        try:
            os.makedirs(os.path.dirname(target) or ".", exist_ok=True)
            with open(target, "w", encoding="utf-8", newline="\n") as fh:
                fh.write(text)
            print(LINE)
            return
        except OSError:
            continue
    print(LINE)


if __name__ == "__main__":
    main()

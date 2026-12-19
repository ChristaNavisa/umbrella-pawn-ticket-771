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


def validate(line: str) -> str:
    """Gate mirror: one English line, 1..280 chars, no links or lists."""
    cleaned = " ".join(line.split())
    if not 1 <= len(cleaned) <= 280:
        raise ValueError("entry line must be 1..280 characters")
    if "http" in cleaned or cleaned.startswith(("-", "*", "#")):
        raise ValueError("entry line must not be a link or a list")
    return cleaned


def main() -> None:
    line = validate(LINE)
    text = line + "\n"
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

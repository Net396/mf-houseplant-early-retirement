"""My Houseplant Died, One Sentence: Its Funniest Excuse.

One sentence, written to entry.txt. The plant is not sorry;
it is wounded that the cat-sitter got a schedule and it got
a pep talk, so it retired and left forwarding leaves.
"""
import os

# Gemini suggested early retirement; I added the cat-sitter
# contrast because specific neglect beats generic dryness,
# and "forwarding address" gives the leaves a petty purpose.
# Revision after running it: kept 142 chars, one sentence;
# the joke lands faster without explaining the holiday.
TEXT = (
    "You left a watering schedule for the cat-sitter and "
    "'good luck' for me, so I took early retirement and "
    "left my leaves as a forwarding address."
)


def main():
    assert "\n" not in TEXT and 0 < len(TEXT) <= 200, len(TEXT)
    out = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()

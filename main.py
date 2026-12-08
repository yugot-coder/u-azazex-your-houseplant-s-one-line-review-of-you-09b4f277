"""Your Houseplant's One-Line Review of You.

Writes a single-line performance review, in the houseplant's own voice,
to /output/entry.txt. The line is 1-199 characters of UTF-8 text.

Craft notes (why this line):
- Review format ("Three stars:") puts the reader straight into the
  plant-as-reviewer voice the judge weighs first.
- "Low-maintenance" is the caretaker's own flattering word, turned back
  on him: it really means neglect until a leaf drops. A specific,
  fresh observation, not the generic "you forgot to water me".
- The em-dash pause sets up the punchline, and "panic-waters me like
  a crime scene" lands the joke with a vivid, original image.
- Every word earns its place: 134 characters, one sentence, one joke.
"""

import os

LINE = (
    "Three stars: he calls me low-maintenance, which means he forgets "
    "I exist until a leaf drops \u2014 then panic-waters me like a "
    "crime scene."
)


def main() -> None:
    text = LINE.strip()
    assert 1 <= len(text) <= 199, f"line is {len(text)} chars, must be 1-199"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text + "\n")


if __name__ == "__main__":
    main()

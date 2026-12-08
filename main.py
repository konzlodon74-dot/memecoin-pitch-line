"""One-line memecoin pitch entry for the make.fun bounty.

Writes exactly one pitch sentence to /output/entry.txt, creating
the output directory first if it does not exist yet.
"""

import os

# The pitch: one sentence, under 280 characters.
SENTENCE = (
    "This coin has no roadmap, no utility, and no shame, just a frog, "
    "a dream, and a community that will hold it to the moon or to zero, together."
)


def write_pitch(path="/output/entry.txt"):
    """Write the pitch sentence to the given path."""
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(SENTENCE)


def main():
    write_pitch()


if __name__ == "__main__":
    main()

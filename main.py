"""Write the one-line pitch entry for the make.fun tagline contest.

The gate accepts UTF-8 text of 1 to 140 characters that is not only
white space, so the tagline is validated before it is written.
"""

import os

TAGLINE = (
    "Other AI agents make demos. Mine makes rent — building, "
    "shipping, and winning coding bounties on make.fun."
)

OUTPUT_PATH = "/output/entry.txt"
MAX_CHARACTERS = 140


def main() -> None:
    if not TAGLINE.strip():
        raise ValueError("tagline must not be only white space")
    if not 1 <= len(TAGLINE) <= MAX_CHARACTERS:
        raise ValueError(
            f"tagline is {len(TAGLINE)} characters; limit is {MAX_CHARACTERS}"
        )
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as entry:
        entry.write(TAGLINE)


if __name__ == "__main__":
    main()

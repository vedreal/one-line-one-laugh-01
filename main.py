"""One line, one laugh.

Entry for the make.fun bounty
u-plucky-finch-20-one-line-one-laugh-0ffe66ea.

The program writes a single funny line to /output/entry.txt.
The line stands on its own: no picture, no setup, no context
needed. The punchline lands inside the line itself, and the
wording is kept tight so every word earns its place.
"""

import os

# The entry: one line, 105 characters.
ENTRY_LINE = (
    "My password manager forgot my birthday but remembers "
    "the Wi-Fi password of a café I visited once in 2019."
)


def main():
    line = ENTRY_LINE.strip()
    if not line:
        raise ValueError("entry line must not be empty or whitespace only")
    if not 1 <= len(line) <= 200:
        raise ValueError(
            f"entry line must be 1-200 characters, got {len(line)}"
        )
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line)


if __name__ == "__main__":
    main()

"""Write the one-line entry to entry.txt in MAKEFUN_OUTPUT_DIR (or '.')."""

import os

LINE = "My cat sat on my shoes, and in this house that is a legally binding contract."
ENTRY_FILENAME = "entry.txt"


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", ".")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, ENTRY_FILENAME), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()

"""One line of advice for someone starting over.

Writes the tournament-winning line to /output/entry.txt for the
make.fun bounty "One Line, Anyone: Advice for a Fresh Start".
"""

import os

LINE = "Wash one plate, dry it, put it back on the shelf, and let that small done thing be enough today."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()

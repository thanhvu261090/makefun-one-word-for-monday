"""Write the Monday replacement word to /output/entry.txt."""

import os

WORD = "Kickoff"  # one word to stand in for Monday: brisk, name-like, easy to say.


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(WORD)


if __name__ == "__main__":
    main()

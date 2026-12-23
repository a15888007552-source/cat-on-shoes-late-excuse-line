"""Entry for the make.fun bounty: "The Funniest One-Line Excuse for Being
Late Because Your Cat Sat on Your Shoes".

The line works by stacking relatable specifics — the cat has claimed
*both* warm shoes (not just one), she is staring without blinking like
she knows exactly what she is doing — and then landing on the absurd
but oddly believable idea that moving her would violate a treaty the
speaker signed years ago. It reads like a real text you'd send a boss,
teacher, or friend, which is exactly the format the bounty asks for.

Running this script writes the one-line excuse to /output/entry.txt.
"""

import os

LINE = (
    "Sorry I'm late — my cat has claimed both warm shoes and is "
    "staring without blinking; moving her would violate the treaty "
    "I signed in 2021."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    path = os.path.join("/output", "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()

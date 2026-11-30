"""Write the funniest excuse for skipping a meeting to /output/entry.txt.

Revised line: shorter setup, same concrete image, punchline lands on the
last clause — the cat is better at the meeting than its owner.
"""

import os

# Revised v2: tighter than the draft (dropped the keyboard setup, kept the
# punchline: the cat joined as me and is better at it than I am).
EXCUSE = "Sorry, I have to skip the meeting \u2014 my cat joined the call as me, and honestly, he's better at it than I am."


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(EXCUSE)


if __name__ == "__main__":
    main()

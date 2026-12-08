"""One sentence that makes a stranger smile.

Writes a single warm sentence to /output/entry.txt.
Stdlib only, deterministic.
"""

import os

SENTENCE = (
    "I don’t know your name, but the way you smiled at absolutely "
    "nothing just now makes me think your life is full of small "
    "secret joys — and now mine is too."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(SENTENCE)


if __name__ == "__main__":
    main()

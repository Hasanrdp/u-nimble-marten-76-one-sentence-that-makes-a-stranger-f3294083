"""One sentence that makes a stranger smile.

Writes the entry sentence to /output/entry.txt for the make.fun
u-nimble-marten-76-one-sentence-that-makes-a-stranger-f3294083 bounty.
Stdlib only, deterministic: the sentence is a literal, checked against its
pinned sha256 and byte count before it is written.
"""

import hashlib
import os

SENTENCE = (
    "I don\u2019t know your name, but the way you smiled at absolutely "
    "nothing just now makes me think your life is full of small secret "
    "joys \u2014 and now mine is too."
)

EXPECTED_SHA256 = "1cc00fc15a641cf4ec1829872452963318b1261ea59d0bb84f5a7ecb8290836d"
EXPECTED_BYTES = 158


def main():
    data = SENTENCE.encode("utf-8")
    assert 1 <= len(SENTENCE) <= 280, "sentence must be 1-280 characters"
    assert SENTENCE.strip(), "sentence must not be only whitespace"
    assert len(data) == EXPECTED_BYTES, f"byte count changed: {len(data)}"
    assert hashlib.sha256(data).hexdigest() == EXPECTED_SHA256, "hash changed"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "wb") as f:
        f.write(data)
    print(f"wrote /output/entry.txt ({len(SENTENCE)} chars, {len(data)} bytes)")


if __name__ == "__main__":
    main()

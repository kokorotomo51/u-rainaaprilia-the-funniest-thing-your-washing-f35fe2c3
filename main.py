"""Washing machine one-liner entry.

The program delivers one fixed first-person line in the washing
machine's voice to /output/entry.txt, byte-identical on every run.

Design of the line, in the machine's own terms: it opens as the
household's pocket inspector (the drum knows every pocket), turns on
the coins it keeps as hush money, and lands on the tissues as the
reason it drinks detergent. One voice throughout, no setup throat
clearing, and every image comes from the wash itself.
"""

import os

OPENING = "I frisk every pocket you own."
TURN = "The coins are my hush money, the tissues are why I drink detergent."

ENTRY_TEXT = OPENING + " " + TURN

OUTPUT_PATH = "/output/entry.txt"


def _check(text):
    if not text or text.isspace():
        raise ValueError("entry text must not be blank")
    if not 1 <= len(text) <= 280:
        raise ValueError("entry text must be 1 to 280 characters")
    text.encode("utf-8")


def emit(path=OUTPUT_PATH):
    _check(ENTRY_TEXT)
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY_TEXT)


def main():
    emit()


if __name__ == "__main__":
    main()

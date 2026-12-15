"""The 5 A.M. Alarm Clock Text-Off.

Writes one short funny line to /output/entry.txt and prints it to
stdout.

The line gives the alarm clock a divided loyalty: it works for the
confident version of its owner who set it at bedtime, not for the
version who now has to get up. That split is the whole joke, told in
the cheerful, faintly smug voice of an appliance that knows exactly
whose side it is on, and it names 5 a.m. up front so the text lands
on the first read with no setup to work out.
"""

import os

LINE = (
    "It's 5 a.m.! I work for the you who went to bed, "
    "not the you who has to get up."
)

OUTPUT_PATH = os.path.join(
    os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"), "entry.txt"
)


def main() -> None:
    text = LINE.strip()
    if not 1 <= len(text) <= 140:
        raise ValueError("entry must be 1 to 140 characters, got %d" % len(text))
    if not text.strip():
        raise ValueError("entry must not be only white space")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if not text.endswith("."):
        raise ValueError("entry must end with a period")
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(text)
    with open(OUTPUT_PATH, "r", encoding="utf-8") as handle:
        if handle.read() != text:
            raise ValueError("written entry does not match the line")
    print(text)


if __name__ == "__main__":
    main()

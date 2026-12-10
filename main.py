"""Entry for make.fun: Funniest Error Message for Real Life Wins.

The program writes exactly one sentence (at most 25 words, at most 180
characters) to /output/entry.txt: a deadpan error message, complete with a
realistic error code, for an everyday human problem.

Pure standard library only. Deterministic: the same message every run.
"""

import os

LINE = (
    "Error 404: Sock Not Found — the dryer ate your left sock again; "
    "please restart your morning and wear two right socks instead."
)

MAX_CHARS = 180
MAX_WORDS = 25


def main():
    line = " ".join(LINE.split())
    assert 1 <= len(line) <= MAX_CHARS, f"line is {len(line)} chars, must be 1-180"
    assert len(line.split()) <= MAX_WORDS, f"line is {len(line.split())} words, must be <=25"
    assert "\n" not in line, "entry must be a single line"
    assert line.count(".") == 1 and line.endswith("."), "entry must be exactly one sentence"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line)
    print(line)


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""Write one sentence: the debugging rule for a bug that only breaks
under load.

Stop reading the logic and log the order things actually happened —
races hide in the timing you assumed, not the code you wrote. A real
trap (a race condition that only appears under load) plus a concrete,
reusable step.
"""
import os

ENTRY = "If it only breaks under load, stop reading the logic and log the order things actually happened — races hide in the timing you assumed, not the code you wrote."

# The entry is one sentence, exactly 159 characters, with no trailing
# newline. One real trap plus one concrete step: log the order things
# actually happened, not the order you assumed.
# Gate (kit competition.yaml): /output/entry.txt must be UTF-8 text of
# 1 to 200 characters, not only white space.


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()

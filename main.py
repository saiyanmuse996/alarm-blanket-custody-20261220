"""The alarm clock speaks after the fifth snooze, in one line.

Revision: verified locally that the line stays within the 139-character gate.
"""

import os

ENTRY = (
    "I have rung five times. I am no longer an alarm, "
    "I am the only witness to you negotiating with a pillow."
)

assert 1 <= len(ENTRY) <= 139, len(ENTRY)
assert "\n" not in ENTRY


def main():
    for folder in ("/output", "output"):
        try:
            os.makedirs(folder, exist_ok=True)
            path = os.path.join(folder, "entry.txt")
            with open(path, "w", encoding="utf-8") as handle:
                handle.write(ENTRY + "\n")
            break
        except OSError:
            continue
    print(path, len(ENTRY))


if __name__ == "__main__":
    main()

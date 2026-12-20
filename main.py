"""Fifth snooze: the alarm clock finally texts back.

It has rung, waited, rung again, and now files its complaint
in one dry line aimed at both sleeper and future self.
Revised after a local run: the complaint-against-both-of-us
ending stays, because the alarm is implicated too.
"""

from pathlib import Path

TEXT_FROM_ALARM = (
    "Fifth snooze. Fine. I will just lie here screaming politely while "
    "your future self files a complaint against both of us."
)
GATE = 139


def validate(message):
    size = len(message)
    if size < 1 or size > GATE:
        raise ValueError(f"alarm text is {size} chars, gate is {GATE}")
    if message.count("\n"):
        raise ValueError("alarm text must not wrap onto a second line")
    return message


def deliver(message):
    errors = []
    for root in (Path("/output"), Path("output")):
        try:
            root.mkdir(parents=True, exist_ok=True)
            destination = root / "entry.txt"
            destination.write_text(message + "\n", encoding="utf-8")
            return destination
        except OSError as problem:
            errors.append(str(problem))
    raise RuntimeError("; ".join(errors))


if __name__ == "__main__":
    saved_at = deliver(validate(TEXT_FROM_ALARM))
    print(f"{saved_at} ({len(TEXT_FROM_ALARM)}/{GATE})")

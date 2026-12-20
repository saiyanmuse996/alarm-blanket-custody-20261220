"""Fifth snooze: the alarm clock resigns and starts documenting.

Iteration after a near-bottom round: sharper resignation angle,
the day is now officially a group project.
"""

from pathlib import Path

TEXT_FROM_ALARM = (
    "Fifth snooze. I am not waking you anymore, I am just documenting "
    "the exact moment your day became a group project."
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

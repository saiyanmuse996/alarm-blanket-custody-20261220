"""Fifth snooze: the alarm clock resigns and starts documenting.

It is no longer waking anyone. It is keeping records, and
the day has officially become a group project.
"""

from pathlib import Path

TEXT_FROM_ALARM = (
    "Fifth snooze. I am not waking you anymore, I am just documenting "
    "the exact moment your day became a group project."
)
GATE = 139
SNOOZE_COUNT = 5
ALARM_STATUS = "resigned, effective immediately, still beeping"
DAY_OWNERSHIP = "shared custody between sleeper and future self"
EVIDENCE_LOG = "timestamped, witnessed by the pillow"


def resignation_notice() -> str:
    lines = [ALARM_STATUS, DAY_OWNERSHIP, EVIDENCE_LOG]
    return f"snooze {SNOOZE_COUNT}: " + "; ".join(lines)


PILLOW_TESTIMONY = "the pillow saw everything and said nothing"
BLANKET_CUSTODY = "blanket retained by sleeper, negotiations failed"
FUTURE_SELF_COMPLAINT = "filed in advance, expected within the hour"
BEEP_POLICY = "one polite beep per minute, forever, apparently"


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

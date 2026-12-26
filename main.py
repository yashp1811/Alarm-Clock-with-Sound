"""Command-line alarm clock: waits until a given time, then plays a sound."""
import datetime
import sys
import time
from pathlib import Path

SOUND_FILE = Path(__file__).with_name("sound.wav")
TIME_FORMATS = ("%H:%M:%S", "%H:%M", "%I:%M:%S %p", "%I:%M %p", "%I:%M:%S%p", "%I:%M%p")


def parse_time(text):
    """Accept 24-hour (14:30:00) or 12-hour (02:30:00 PM) times."""
    for fmt in TIME_FORMATS:
        try:
            return datetime.datetime.strptime(text.strip().upper(), fmt).time()
        except ValueError:
            continue
    raise ValueError(f"Could not read the time: {text!r}")


def next_occurrence(alarm_time, now):
    """Return the next datetime matching alarm_time, today or tomorrow."""
    target = datetime.datetime.combine(now.date(), alarm_time)
    return target if target > now else target + datetime.timedelta(days=1)


def play_sound():
    """Play sound.wav on Windows if it exists, otherwise use the system beep."""
    if sys.platform == "win32":
        import winsound
        if SOUND_FILE.exists():
            winsound.PlaySound(str(SOUND_FILE), winsound.SND_FILENAME)
        else:
            for _ in range(5):
                winsound.Beep(1000, 500)
    else:
        for _ in range(5):
            print("\a", end="", flush=True)
            time.sleep(0.5)


def main():
    try:
        alarm_time = parse_time(input("Alarm time (e.g. 14:30:00 or 02:30:00 PM): "))
    except ValueError as error:
        raise SystemExit(str(error))

    target = next_occurrence(alarm_time, datetime.datetime.now())
    print(f"Alarm set for {target:%Y-%m-%d %H:%M:%S}. Press Ctrl+C to cancel.")
    try:
        while datetime.datetime.now() < target:
            time.sleep(0.5)
    except KeyboardInterrupt:
        raise SystemExit("\nAlarm cancelled.")
    print("Time's up!")
    play_sound()


if __name__ == "__main__":
    main()

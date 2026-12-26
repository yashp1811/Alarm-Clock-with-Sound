# Alarm Clock with Sound

A command-line alarm clock in Python. Enter a time, leave it running, and it sounds an alarm when that time arrives.

## Features

- Accepts 24-hour (`14:30:00`) and 12-hour (`02:30:00 PM`) times
- Schedules the alarm for tomorrow if the time has already passed today
- Plays your own sound on Windows, or a system beep if no sound file is present
- Uses the terminal bell on macOS and Linux
- No third-party dependencies

## Run it

Requires Python 3.6+.

```bash
git clone https://github.com/yashp1811/Alarm-Clock-with-Sound.git
cd Alarm-Clock-with-Sound
python main.py
```

```
Alarm time (e.g. 14:30:00 or 02:30:00 PM): 02:30:00 PM
Alarm set for 2026-01-15 14:30:00. Press Ctrl+C to cancel.
```

To use your own sound on Windows, place a WAV file named `sound.wav` next to `main.py`.

## License

[MIT](LICENSE)

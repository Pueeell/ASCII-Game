import sys
import time


def play_spinner(
    duration=2.0,
    delay=0.1,
    message="Processing",
    color="\033[1;33m",
):
    frames = ["⠋", "⠙", "⠹", "⠸", "⠼", "⠴", "⠦", "⠧", "⠇", "⠏"]
    end_time = time.time() + duration
    i = 0
    while time.time() < end_time:
        frame = frames[i % len(frames)]
        sys.stdout.write(
            f"\r{color}{frame} {message}... \033[0m"
        )
        sys.stdout.flush()
        time.sleep(delay)
        i += 1
    sys.stdout.write("\r" + " " * (len(message) + 10) + "\r")
    sys.stdout.flush()


def play_pulse(
    duration=1.5,
    delay=0.15,
    message="Calculating Compatibility",
):
    hearts = ["♡", " ", "♥", " "]
    end_time = time.time() + duration
    i = 0
    while time.time() < end_time:
        h = hearts[i % len(hearts)]
        sys.stdout.write(
            f"\r\033[1;35m{h} {message} {h}\033[0m"
        )
        sys.stdout.flush()
        time.sleep(delay)
        i += 1
    sys.stdout.write("\r" + " " * (len(message) + 10) + "\r")
    sys.stdout.flush()
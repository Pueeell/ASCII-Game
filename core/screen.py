import os
import sys
import termios
import tty

RESET = "\033[0m"
BOLD = "\033[1m"
MAGENTA = "\033[1;35m"
CYAN = "\033[1;36m"
GREEN = "\033[1;32m"
RED = "\033[1;31m"


def get_key():
    fd = sys.stdin.fileno()
    old_settings = termios.tcgetattr(fd)
    try:
        tty.setraw(fd)
        ch = sys.stdin.read(1)
        if ch == "\x1b":
            if sys.stdin.read(1) == "[":
                return {
                    "A": "UP",
                    "B": "DOWN",
                    "C": "RIGHT",
                    "D": "LEFT",
                }.get(sys.stdin.read(1), ch)
        elif ch in ("\r", "\n"):
            return "ENTER"
        elif ch.lower() == "q":
            return "Q"
        return ch
    finally:
        termios.tcsetattr(fd, termios.TCSADRAIN, old_settings)


def clear_screen():
    os.system("cls" if os.name == "nt" else "clear")


def draw_header(title):
    clear_screen()
    print(f"{MAGENTA}{'=' * 50}")
    print(f"  {title}")
    print(f"{'=' * 50}{RESET}\n")


def pause(prompt="\nPress Enter to continue..."):
    input(prompt)


def navigate_menu(title, options):
    selected = 0
    while True:
        draw_header(title)
        print(
            "Use UP/DOWN arrows to navigate, ENTER to select:\n"
        )
        for i, opt in enumerate(options):
            prefix = f"{CYAN} >  " if i == selected else "    "
            suffix = RESET if i == selected else ""
            print(f"{prefix}{opt}{suffix}")

        key = get_key()
        if key == "UP":
            selected = (selected - 1) % len(options)
        elif key == "DOWN":
            selected = (selected + 1) % len(options)
        elif key == "ENTER":
            return selected


def ask_yes_no(question):
    draw_header(question)
    print("Press 'y' for Yes, or 'n' for No:\n")
    while True:
        key = get_key().lower()
        if key == "y":
            return True
        elif key == "n":
            return False
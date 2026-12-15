import os
import select
import sys
import termios
import time
import tty
import core.screen as screen

RESET = "\033[0m"
BOLD = "\033[1m"
MAGENTA = "\033[1;35m"
CYAN = "\033[1;36m"
GREEN = "\033[1;32m"
RED = "\033[1;31m"
YELLOW = "\033[1;33m"

WIDTH = 60
HEIGHT = 15


class MarioGame:

    def __init__(self):
        self.reset()

    def reset(self):
        self.x = 3
        self.y = HEIGHT - 2
        self.vy = 0
        self.is_jumping = False
        self.score = 0
        self.start_time = time.time()
        self.game_over = False
        self.won = False

        # Level layout
        self.coins = [(15, HEIGHT - 4), (28, HEIGHT - 5), (42, HEIGHT - 4)]
        self.blocks = [
            (20, HEIGHT - 4),
            (21, HEIGHT - 4),
            (22, HEIGHT - 4),
        ]
        self.enemies = [
            {"x": 25, "y": HEIGHT - 2, "dir": -1},
            {"x": 45, "y": HEIGHT - 2, "dir": 1},
        ]
        self.flag_x = 55

    def get_input(self):
        # Non-blocking key check
        if select.select([sys.stdin], [], [], 0.01)[0]:
            ch = sys.stdin.read(1)
            if ch == "\x1b":
                if select.select([sys.stdin], [], [], 0.01)[0]:
                    if sys.stdin.read(1) == "[":
                        if select.select([sys.stdin], [], [], 0.01)[0]:
                            arrow = sys.stdin.read(1)
                            if arrow == "C":
                                return "RIGHT"
                            if arrow == "D":
                                return "LEFT"
                            if arrow == "A":
                                return "UP"
            elif ch.lower() == "q":
                return "Q"
        return None

    def update(self):
        if self.game_over or self.won:
            return

        # Input handling
        key = self.get_input()
        if key == "Q":
            self.game_over = True
            return
        if key == "RIGHT" and self.x < WIDTH - 2:
            self.x += 1
        if key == "LEFT" and self.x > 1:
            self.x -= 1
        if key == "UP" and not self.is_jumping:
            self.vy = -2.2
            self.is_jumping = True

        # Gravity & Physics
        self.y += self.vy
        self.vy += 0.35  # Gravity pull

        # Floor collision
        if self.y >= HEIGHT - 2:
            self.y = HEIGHT - 2
            self.vy = 0
            self.is_jumping = False

        # Block collision from below/above
        for bx, by in self.blocks:
            if int(self.x) == bx and int(self.y) == by:
                if self.vy > 0:  # landing on block
                    self.y = by - 1
                    self.vy = 0
                    self.is_jumping = False

        # Collect coins
        self.coins = [
            c
            for c in self.coins
            if not (
                int(self.x) == c[0]
                and int(self.y) <= c[1]
                and int(self.y) >= c[1] - 1
            )
        ]
        if len(self.coins) < (3 - self.score):
            self.score += 1

        # Move enemies
        for e in self.enemies:
            e["x"] += e["dir"] * 0.3
            if e["x"] <= 10 or e["x"] >= 50:
                e["dir"] *= -1

            # Enemy collision
            if (
                abs(self.x - e["x"]) < 0.8
                and abs(self.y - e["y"]) < 0.8
            ):
                self.game_over = True

        # Win condition
        if self.x >= self.flag_x:
            self.won = True

    def draw(self):
        screen.clear_screen()
        elapsed = int(time.time() - self.start_time)
        print(
            f"{MAGENTA}=== ASCII MARIO ==={RESET} | Time: {elapsed}s | Score: {YELLOW}{self.score}{RESET} | [Q] Quit"
        )

        # Build screen buffer
        grid = [
            [" " for _ in range(WIDTH)] for _ in range(HEIGHT)
        ]

        # Borders & Ground
        for x in range(WIDTH):
            grid[HEIGHT - 1][x] = "="
        for y in range(HEIGHT):
            grid[y][0] = "|"
            grid[y][WIDTH - 1] = "|"

        # Flagpole
        for y in range(2, HEIGHT - 1):
            grid[y][self.flag_x] = "I"
        grid[2][self.flag_x + 1] = ">"

        # Blocks
        for bx, by in self.blocks:
            grid[by][bx] = "#"

        # Coins
        for cx, cy in self.coins:
            grid[cy][cx] = f"{YELLOW}o{RESET}"

        # Enemies
        for e in self.enemies:
            grid[int(e["y"])][int(e["x"])] = f"{RED}G{RESET}"

        # Mario
        mx, my = int(self.x), int(self.y)
        if 0 <= my < HEIGHT and 0 <= mx < WIDTH:
            grid[my][mx] = f"{CYAN}M{RESET}"

        # Render
        for row in grid:
            print("".join(row))

        if self.game_over:
            print(
                f"\n{RED}GAME OVER! You hit a Goomba!{RESET}"
            )
        elif self.won:
            print(f"\n{GREEN}YOU WIN! Reached the flag!{RESET}")


def run():
    fd = sys.stdin.fileno()
    old_settings = termios.tcgetattr(fd)
    try:
        tty.setraw(fd)
        game = MarioGame()
        while not game.game_over and not game.won:
            game.update()
            game.draw()
            time.sleep(0.05)  # ~20 FPS real-time loop
    finally:
        termios.tcsetattr(fd, termios.TCSADRAIN, old_settings)

    if game.game_over or game.won:
        time.sleep(1)
    screen.pause("\nPress Enter to return to menu...")


if __name__ == "__main__":
    run()
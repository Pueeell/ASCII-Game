import os
import random
import select
import sys
import termios
import time
import tty
import core.screen as screen

RESET = "\033[0m"
BOLD = "\033[1m"  # <-- ADDED THIS
MAGENTA = "\033[1;35m"
CYAN = "\033[1;36m"
GREEN = "\033[1;32m"
RED = "\033[1;31m"
YELLOW = "\033[1;33m"
BLUE = "\033[1;34m"

WIDTH = 50
HEIGHT = 16

BASES = ["A", "U", "C", "G"]
ENV_TRAITS = {
    "Acidic": "C",
    "Alkaline": "G",
    "Thermal": "A",
    "Glacial": "U",
}


class MolecularEvolution:

    def __init__(self):
        self.reset()

    def reset(self):
        self.x = WIDTH // 2
        self.y = HEIGHT // 2
        self.genome = [random.choice(BASES) for _ in range(6)]
        self.energy = 100
        self.generation = 1
        self.env = "Thermal"
        self.env_timer = time.time()

        self.nutrients = []
        self.radicals = []
        self.spawn_entities()

    def spawn_entities(self):
        for _ in range(8):
            self.nutrients.append(
                {
                    "x": random.randint(1, WIDTH - 2),
                    "y": random.randint(1, HEIGHT - 2),
                    "base": random.choice(BASES),
                }
            )
        for _ in range(3):
            self.radicals.append(
                {
                    "x": random.randint(1, WIDTH - 2),
                    "y": random.randint(1, HEIGHT - 2),
                    "dx": random.choice([-1, 1]),
                    "dy": random.choice([-1, 1]),
                }
            )

    def get_fitness(self):
        favored = ENV_TRAITS[self.env]
        matches = self.genome.count(favored)
        return (matches / len(self.genome)) * 100

    def get_input(self):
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
                            if arrow == "B":
                                return "DOWN"
            elif ch.lower() == "q":
                return "Q"
            elif ch.lower() == "m":
                return "MUTATE"
        return None

    def update(self):
        if time.time() - self.env_timer > 12:
            self.env = random.choice(list(ENV_TRAITS.keys()))
            self.env_timer = time.time()

        fitness = self.get_fitness()
        drain_rate = 0.15 * (1.0 - (fitness / 100.0)) + 0.02
        self.energy -= drain_rate

        if self.energy <= 0:
            return

        key = self.get_input()
        if key == "Q":
            self.energy = -1
            return
        if key == "RIGHT" and self.x < WIDTH - 2:
            self.x += 1
        if key == "LEFT" and self.x > 1:
            self.x -= 1
        if key == "UP" and self.y > 1:
            self.y -= 1
        if key == "DOWN" and self.y < HEIGHT - 2:
            self.y += 1
        if key == "MUTATE" and self.energy > 15:
            idx = random.randint(0, len(self.genome) - 1)
            self.genome[idx] = random.choice(BASES)
            self.energy -= 10

        for r in self.radicals:
            r["x"] += r["dx"]
            r["y"] += r["dy"]
            if r["x"] <= 1 or r["x"] >= WIDTH - 2:
                r["dx"] *= -1
            if r["y"] <= 1 or r["y"] >= HEIGHT - 2:
                r["dy"] *= -1

            if abs(self.x - r["x"]) < 1 and abs(self.y - r["y"]) < 1:
                self.energy -= 20
                if self.genome:
                    self.genome.pop(random.randint(0, len(self.genome) - 1))
                r["dx"] *= -1
                r["dy"] *= -1

        new_nutrients = []
        for n in self.nutrients:
            if self.x == n["x"] and self.y == n["y"]:
                self.energy = min(150, self.energy + 15)
                self.genome.append(n["base"])

                if len(self.genome) >= 12:
                    self.generation += 1
                    fav = ENV_TRAITS[self.env]
                    self.genome.sort(
                        key=lambda b: b == fav, reverse=True
                    )
                    self.genome = self.genome[:6]
                    self.energy = 100
            else:
                new_nutrients.append(n)

        self.nutrients = new_nutrients
        if len(self.nutrients) < 4:
            self.spawn_entities()

    def draw(self):
        screen.clear_screen()
        genome_str = "".join(self.genome)
        fit = self.get_fitness()

        print(
            f"{MAGENTA}=== MOLECULAR EVOLUTION ==={RESET} | Gen: {self.generation} | Env: {BLUE}{self.env}{RESET} (Favors {ENV_TRAITS[self.env]})"
        )
        print(
            f"Energy: {GREEN}{int(self.energy)}%{RESET} | Fitness: {CYAN}{fit:.1f}%{RESET} | RNA: {YELLOW}{genome_str}{RESET}"
        )
        print(
            f"Controls: {BOLD}ARROWS{RESET} move | {BOLD}M{RESET} mutate (-10 NRG) | {BOLD}Q{RESET} quit"
        )

        grid = [
            [" " for _ in range(WIDTH)] for _ in range(HEIGHT)
        ]

        for x in range(WIDTH):
            grid[0][x] = "-"
            grid[HEIGHT - 1][x] = "-"
        for y in range(HEIGHT):
            grid[y][0] = "|"
            grid[y][WIDTH - 1] = "|"

        for n in self.nutrients:
            color = (
                GREEN
                if n["base"] == ENV_TRAITS[self.env]
                else RESET
            )
            grid[n["y"]][n["x"]] = f"{color}{n['base']}{RESET}"

        for r in self.radicals:
            grid[int(r["y"])][int(r["x"])] = f"{RED}*{RESET}"

        grid[self.y][self.x] = f"{CYAN}@{RESET}"

        for row in grid:
            print("".join(row))

        if self.energy <= 0:
            print(
                f"\n{RED}EXTINCTION! Your ribozyme denatured.{RESET}"
            )


def run():
    fd = sys.stdin.fileno()
    old_settings = termios.tcgetattr(fd)
    try:
        tty.setraw(fd)
        game = MolecularEvolution()
        while game.energy > 0:
            game.update()
            game.draw()
            time.sleep(0.08)
    finally:
        termios.tcsetattr(fd, termios.TCSADRAIN, old_settings)

    time.sleep(1)
    screen.pause("\nPress Enter to return to menu...")


if __name__ == "__main__":
    run()
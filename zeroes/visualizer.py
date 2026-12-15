import core.effects as effects
import core.screen as screen

NAME = "ASCII Visualizer"
DESC = "Displays compatibility scores as an ASCII bar chart"


def run(zemath_module):
    print(f"{screen.CYAN}Loading ASCII Data Visualizer...{screen.RESET}")
    effects.play_spinner(duration=1.2, message="Rendering chart")

    history = zemath_module.load_history()
    if not history:
        print(
            f"{screen.RED}No history records found to visualize!{screen.RESET}"
        )
        return

    print(
        f"\n{screen.BOLD}COMPATIBILITY SCORE DISTRIBUTION:{screen.RESET}"
    )
    print("=" * 55)

    max_bar_width = 25

    for idx, record in enumerate(history):
        names = " + ".join(record.get("names", []))
        if len(names) > 18:
            names = names[:15] + "..."

        score = record.get("compatibility_score", 0.0)
        bar_len = int((score / 100.0) * max_bar_width)

        if score >= 80:
            color = screen.GREEN
        elif score >= 50:
            color = screen.CYAN
        else:
            color = screen.RED

        bar = f"{color}{'█' * bar_len}{'░' * (max_bar_width - bar_len)}{screen.RESET}"

        # Changed {idx:<2} to {idx + 1:<2} so it starts at #1
        print(f"#{idx + 1:<2} {names:<18} | {bar} {score:>6.2f}%")

    print("=" * 55)

    scores = [r.get("compatibility_score", 0.0) for r in history]
    avg_score = sum(scores) / len(scores)
    max_score = max(scores)
    min_score = min(scores)

    print(
        f"{screen.BOLD}Total Matches:{screen.RESET} {len(history)}  |  "
        f"{screen.BOLD}Avg:{screen.RESET} {avg_score:.2f}%  |  "
        f"{screen.BOLD}High:{screen.RESET} {max_score:.2f}%  |  "
        f"{screen.BOLD}Low:{screen.RESET} {min_score:.2f}%"
    )
    print()
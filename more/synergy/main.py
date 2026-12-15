import core.effects as effects
import core.screen as screen
from more.synergy import engine


def run():
    screen.draw_header("SYNERGY CALCULATOR")
    names = []
    while True:
        prompt = (
            "Enter first name: "
            if not names
            else "Enter next name: "
        )
        name = input(prompt).strip()
        if not name:
            if len(names) < 2:
                print(f"{screen.RED}Need at least 2!{screen.RESET}")
                screen.pause()
                return
            break
        names.append(name)
        if len(names) >= 2:
            if not screen.ask_yes_no("Add another?"):
                break

    effects.play_pulse(
        duration=1.5, message="Calculating Synergy"
    )
    data = [engine.get_name_data(n) for n in names]
    score = engine.calculate_compatibility(data)
    engine.save_result(data, score)

    print(
        f"\n{screen.MAGENTA}SYNERGY SCORE: {score}% for {' + '.join(names)}{screen.RESET}\n"
    )
    screen.pause()
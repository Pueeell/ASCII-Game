import core.effects as effects
import core.screen as screen

NAME = "Love Booster (+15%)"
DESC = "Adds 15% to the latest score"


def run(zemath_module):
    print(f"{screen.GREEN}Executing Love Booster Mod!{screen.RESET}")
    effects.play_spinner(duration=1.5, message="Boosting score")
    history = zemath_module.load_history()
    if history:
        old = history[-1]["compatibility_score"]
        new_score = min(100.0, round(old + 15.0, 2))
        history[-1]["compatibility_score"] = new_score
        zemath_module.save_history(history)
        print(f"Boosted latest score from {old}% to {new_score}%")
    else:
        print("No history records found to boost!")
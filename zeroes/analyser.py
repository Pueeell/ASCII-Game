import core.effects as effects
import core.screen as screen

NAME = "Deep Analyzer"
DESC = "Inspects character breakdowns"


def run(zemath_module):
    print(f"{screen.CYAN}Executing Deep Analyzer Mod!{screen.RESET}")
    effects.play_spinner(duration=1.5, message="Analyzing breakdown")
    history = zemath_module.load_history()
    if history:
        latest = history[-1]
        print(f"Match: {' + '.join(latest['names'])}")
        for p in latest.get("breakdown", []):
            print(
                f"  {p['name']}: Unique Chars={p['unique_chars']}, Sum={p['sum_digits']}"
            )
    else:
        print("No history records to analyze!")
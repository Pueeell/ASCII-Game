import importlib
import os
import sys
import core.effects as effects
import core.history as history
import core.screen as screen
from core.mods_loader import menu_mods
import zemath


def menu_start():
    screen.draw_header("START CALCULATOR")
    names = []
    while True:
        prompt = (
            "Enter name of the first person: "
            if not names
            else "Enter next person's name: "
        )
        name = input(prompt).strip()
        if not name:
            if len(names) < 2:
                print(
                    f"{screen.RED}Need at least 2 people! Cancelling...{screen.RESET}"
                )
                screen.pause()
                return
            break
        names.append(name)
        if len(names) >= 2:
            if not screen.ask_yes_no("Add another person?"):
                break
    print()
    effects.play_pulse(duration=2.0)
    people_data = [zemath.get_name_data(name) for name in names]
    score = zemath.calculate_compatibility(people_data)
    zemath.save_result(people_data, score)
    print(
        f"\n{screen.MAGENTA}MATCH SCORE: {score}% for {' + '.join(names)}{screen.RESET}\n"
    )
    screen.pause("Press Enter to return to main menu...")


def menu_settings():
    screen.draw_header("SETTINGS")
    print("No settings available yet.\n")
    screen.navigate_menu("SETTINGS", ["Back to Main Menu"])


def menu_more():
    more_dir = os.path.join(
        os.path.dirname(os.path.abspath(__file__)), "more"
    )
    if not os.path.exists(more_dir):
        os.makedirs(more_dir, exist_ok=True)

    games = []
    for item in os.listdir(more_dir):
        subpath = os.path.join(more_dir, item)
        if os.path.isdir(subpath) and os.path.exists(
            os.path.join(subpath, "main.py")
        ):
            games.append(item)

    while True:
        if not games:
            options = [
                "No additional games found",
                "Back to Main Menu",
            ]
            choice = screen.navigate_menu("MORE GAMES", options)
            break

        options = [
            g.capitalize() for g in games
        ] + ["Back to Main Menu"]
        choice = screen.navigate_menu("MORE GAMES", options)

        if choice == len(games):
            break

        game_name = games[choice]
        module_path = f"more.{game_name}.main"
        try:
            if module_path in sys.modules:
                mod = importlib.reload(sys.modules[module_path])
            else:
                mod = importlib.import_module(module_path)

            if hasattr(mod, "run"):
                mod.run()
            elif hasattr(mod, "main"):
                mod.main()
        except Exception as e:
            print(f"Error launching {game_name}: {e}")
            screen.pause()


def menu_dev_studio():
    root = os.path.dirname(os.path.abspath(__file__))

    while True:
        # Gather all python files in more/ and zeroes/
        files = []
        for folder in ["more", "zeroes"]:
            folder_path = os.path.join(root, folder)
            if os.path.exists(folder_path):
                for r, d, f in os.walk(folder_path):
                    for file in f:
                        if (
                            file.endswith(".py")
                            and file != "__init__.py"
                        ):
                            rel_path = os.path.relpath(
                                os.path.join(r, file), root
                            )
                            files.append(rel_path)

        if not files:
            screen.draw_header("DEVELOPER STUDIO")
            print("No editable files found.")
            screen.pause()
            return

        options = files + ["Back to Main Menu"]
        choice = screen.navigate_menu(
            "DEVELOPER STUDIO - SELECT FILE", options
        )

        if choice == len(files):
            break

        target_file = os.path.join(root, files[choice])

        while True:
            screen.draw_header(f"EDITING: {files[choice]}")
            with open(target_file, "r") as f:
                content = f.read()

            print(
                f"{screen.CYAN}--- FILE PREVIEW (Last 15 lines) ---{screen.RESET}"
            )
            lines = content.splitlines()
            for line in lines[-15:]:
                print(line)
            print(
                f"{screen.CYAN}------------------------------------{screen.RESET}\n"
            )

            action = screen.navigate_menu(
                f"ACTION ON {files[choice]}",
                [
                    "Append Code to End",
                    "Overwrite Entire File",
                    "Back to File List",
                ],
            )

            if action == 2:
                break
            elif action == 0:
                screen.draw_header(
                    f"APPEND TO {files[choice]}"
                )
                print(
                    "Type your code below (type 'SAVE' on a new line to finish):\n"
                )
                new_lines = []
                while True:
                    line = input()
                    if line.strip() == "SAVE":
                        break
                    new_lines.append(line)

                with open(target_file, "a") as f:
                    f.write("\n" + "\n".join(new_lines))
                print(
                    f"\n{screen.GREEN}Appended successfully!{screen.RESET}"
                )
                screen.pause()
            elif action == 1:
                if screen.ask_yes_no(
                    f"Overwrite {files[choice]} completely?"
                ):
                    screen.draw_header(
                        f"OVERWRITE {files[choice]}"
                    )
                    print(
                        "Type new code (type 'SAVE' on a new line to finish):\n"
                    )
                    new_lines = []
                    while True:
                        line = input()
                        if line.strip() == "SAVE":
                            break
                        new_lines.append(line)

                    with open(target_file, "w") as f:
                        f.write("\n".join(new_lines))
                    print(
                        f"\n{screen.GREEN}File overwritten!{screen.RESET}"
                    )
                    screen.pause()


def main():
    options = [
        "Start",
        "Settings",
        "Mods",
        "Data",
        "More",
        "Dev Studio",
        "Quit",
    ]
    menus = [
        menu_start,
        menu_settings,
        menu_mods,
        history.menu_data,
        menu_more,
        menu_dev_studio,
    ]

    while True:
        choice = screen.navigate_menu("MAIN MENU", options)
        if choice == 6:
            screen.clear_screen()
            print("Goodbye!")
            break
        menus[choice]()


if __name__ == "__main__":
    main()
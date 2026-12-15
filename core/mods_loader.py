import importlib
import os
import sys
from core import screen
import zemath


def load_mods_from_zeroes():
    mods = []
    # Points to root/zeroes
    root_dir = os.path.dirname(
        os.path.dirname(os.path.abspath(__file__))
    )
    zeroes_dir = os.path.join(root_dir, "zeroes")

    if not os.path.exists(zeroes_dir):
        os.makedirs(zeroes_dir, exist_ok=True)
        with open(
            os.path.join(zeroes_dir, "__init__.py"), "w"
        ) as f:
            pass

    if zeroes_dir not in sys.path:
        sys.path.insert(0, zeroes_dir)

    for filename in os.listdir(zeroes_dir):
        if (
            filename.endswith(".py")
            and filename != "__init__.py"
        ):
            module_name = filename[:-3]
            try:
                if module_name in sys.modules:
                    mod = importlib.reload(
                        sys.modules[module_name]
                    )
                else:
                    mod = importlib.import_module(
                        module_name
                    )

                if hasattr(mod, "NAME") and hasattr(
                    mod, "run"
                ):
                    desc = getattr(
                        mod, "DESC", "Custom mod"
                    )
                    mods.append(
                        {
                            "name": mod.NAME,
                            "desc": desc,
                            "func": mod.run,
                        }
                    )
            except Exception as e:
                print(
                    f"Error loading mod {filename}: {e}"
                )

    return mods


def menu_mods():
    while True:
        mods = load_mods_from_zeroes()
        if not mods:
            options = [
                "No mods found in 'zeroes/' folder",
                "Back to Main Menu",
            ]
            choice = screen.navigate_menu(
                "MODS MANAGER", options
            )
            if choice == 1 or choice == 0:
                break
            continue

        options = [
            f"{m['name']} - {m['desc']}" for m in mods
        ] + ["Back to Main Menu"]
        choice = screen.navigate_menu(
            "MODS MANAGER", options
        )

        if choice == len(mods):
            break

        screen.draw_header(
            f"RUNNING: {mods[choice]['name']}"
        )
        mods[choice]["func"](zemath)
        screen.pause()
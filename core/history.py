import core.effects as effects
import core.screen as screen
import zemath


def display_records(history):
    print(f"{'ID':<6} | {'Names':<32} | {'Score':<8}")
    print("-" * 52)
    for idx, record in enumerate(history):
        names_str = " + ".join(record.get("names", []))
        if len(names_str) > 32:
            names_str = names_str[:29] + "..."
        score = record.get("compatibility_score", 0.0)
        print(f"{idx:<6} | {names_str:<32} | {score:<8.2f}%")
    print("\n")


def menu_list_ids():
    screen.draw_header("LIST RECORDS BY ID")
    history = zemath.load_history()
    if not history:
        print("No history records found.")
    else:
        display_records(history)
    screen.pause()


def menu_delete_multiple():
    history = zemath.load_history()
    if not history:
        screen.draw_header("DELETE MULTIPLE RECORDS")
        print("No history records found.")
        screen.pause()
        return

    selected_indices = set()
    cursor = 0
    total_options = len(history) + 2

    while True:
        screen.draw_header("DELETE MULTIPLE RECORDS")
        print(
            "Use UP/DOWN to move, ENTER to toggle selection [x].\n"
        )
        print(
            f"{'':<3} {'SEL':<5} | {'ID':<4} | {'Names':<28} | {'Score':<6}"
        )
        print("-" * 55)

        for idx, record in enumerate(history):
            names_str = " + ".join(record.get("names", []))
            if len(names_str) > 28:
                names_str = names_str[:25] + "..."
            score = record.get("compatibility_score", 0.0)

            checkbox = (
                "[x]" if idx in selected_indices else "[ ]"
            )
            pointer = ">" if cursor == idx else " "
            line = f" {pointer}  {checkbox:<5} | {idx:<4} | {names_str:<28} | {score:<6.2f}%"

            print(
                f"{screen.CYAN}{line}{screen.RESET}"
                if cursor == idx
                else line
            )

        print("-" * 55)

        confirm_idx = len(history)
        cancel_idx = len(history) + 1

        conf_ptr = ">" if cursor == confirm_idx else " "
        conf_text = f"[ CONFIRM DELETE SELECTED ({len(selected_indices)}) ]"
        print(
            f"{screen.GREEN} {conf_ptr} {conf_text}{screen.RESET}"
            if cursor == confirm_idx
            else f" {conf_ptr} {conf_text}"
        )

        canc_ptr = ">" if cursor == cancel_idx else " "
        canc_text = "[ CANCEL ]"
        print(
            f"{screen.RED} {canc_ptr} {canc_text}{screen.RESET}"
            if cursor == cancel_idx
            else f" {canc_ptr} {canc_text}"
        )

        key = screen.get_key()
        if key == "UP":
            cursor = (cursor - 1) % total_options
        elif key == "DOWN":
            cursor = (cursor + 1) % total_options
        elif key == "ENTER":
            if cursor < len(history):
                if cursor in selected_indices:
                    selected_indices.remove(cursor)
                else:
                    selected_indices.add(cursor)
            elif cursor == confirm_idx:
                if not selected_indices:
                    screen.pause(
                        "\nNo items selected. Press Enter..."
                    )
                    continue
                new_history = [
                    rec
                    for i, rec in enumerate(history)
                    if i not in selected_indices
                ]
                zemath.save_history(new_history)
                effects.play_spinner(
                    duration=1.0, message="Deleting records"
                )
                print(
                    f"\n{screen.GREEN}Deleted {len(selected_indices)} record(s)!{screen.RESET}"
                )
                screen.pause()
                break
            elif cursor == cancel_idx:
                break


def menu_data():
    options = [
        "List Records by ID",
        "Edit a record score",
        "Delete a record",
        "Delete Multiple Records",
        "Clear all data",
        "Back to Main Menu",
    ]
    while True:
        choice = screen.navigate_menu(
            "DATA MANAGEMENT", options
        )
        if choice == 0:
            menu_list_ids()
        elif choice == 3:
            menu_delete_multiple()
        elif choice == 5:
            break
        else:
            history = zemath.load_history()
            if not history:
                screen.pause(
                    "No data available. Press Enter..."
                )
                continue

            if choice == 1:  # Edit
                screen.draw_header("EDIT RECORD SCORE")
                display_records(history)
                try:
                    idx = int(
                        input("Enter ID to edit: ").strip()
                    )
                    if 0 <= idx < len(history):
                        new_s = float(
                            input(
                                f"Enter new score for #{idx}: "
                            ).strip()
                        )
                        history[idx][
                            "compatibility_score"
                        ] = new_s
                        zemath.save_history(history)
                        print(
                            f"{screen.GREEN}Score updated!{screen.RESET}"
                        )
                    else:
                        print(
                            f"{screen.RED}Invalid ID.{screen.RESET}"
                        )
                except ValueError:
                    print(
                        f"{screen.RED}Invalid input.{screen.RESET}"
                    )
                screen.pause()

            elif choice == 2:  # Delete single
                screen.draw_header("DELETE RECORD")
                display_records(history)
                try:
                    idx = int(
                        input("Enter ID to delete: ").strip()
                    )
                    if 0 <= idx < len(history):
                        if screen.ask_yes_no(
                            f"Delete #{idx}?"
                        ):
                            del history[idx]
                            zemath.save_history(history)
                            print(
                                f"{screen.GREEN}Deleted.{screen.RESET}"
                            )
                    else:
                        print(
                            f"{screen.RED}Invalid ID.{screen.RESET}"
                        )
                except ValueError:
                    print(
                        f"{screen.RED}Invalid input.{screen.RESET}"
                    )
                screen.pause()

            elif choice == 4:  # Clear all
                if screen.ask_yes_no("Clear ALL history?"):
                    effects.play_spinner(
                        duration=1.0, message="Clearing data"
                    )
                    zemath.save_history([])
                    print(
                        f"\n{screen.GREEN}All data cleared.{screen.RESET}"
                    )
                    screen.pause()
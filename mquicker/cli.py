"""Command line interface for MQuicker."""

import argparse
import os
import sys

from . import cloud, config, dragon, personalize, reporting, storage, ui

COMMANDS = ("all", "new", "save", "saved", "current", "add", "reanchor", "delete", "rate", "primer")


def build_parser():
    parser = argparse.ArgumentParser(
        prog="mquicker",
        description="MQuicker checks manga and webcomic sites for new chapters.",
        epilog=(
            "Run with no command to open the interactive menu.\n\n"
            "Examples:\n"
            "  python checker.py new\n"
            "  python checker.py save\n"
            "  python checker.py add\n"
        ),
        formatter_class=argparse.RawDescriptionHelpFormatter,
    )
    parser.add_argument("command", nargs="?", choices=COMMANDS, help="action to run, then exit")
    parser.add_argument("--offline", action="store_true", help="do not send usage data to Google Sheets")
    parser.add_argument("--no-browser", action="store_true", help="do not open new utd chapters in a browser")
    parser.add_argument("--version", action="version", version=f"{config.APP_NAME} {config.VERSION}")
    return parser


def run_action(action, mangas, open_browser=True):
    """Run one action by name and return the (possibly changed) manga list."""
    if action == "all":
        reporting.show_all(mangas, open_browser=open_browser)
    elif action == "new":
        reporting.show_new(mangas, open_browser=open_browser)
    elif action == "save":
        reporting.save_results(mangas)
    elif action == "saved":
        reporting.view_saved()
    elif action == "current":
        personalize.change_current(mangas)
    elif action == "add":
        personalize.add(mangas)
    elif action == "reanchor":
        personalize.reanchor(mangas)
    elif action == "delete":
        personalize.delete_manga(mangas)
    elif action == "rate":
        personalize.rate(mangas)
    elif action == "primer":
        mangas = personalize.setup(mangas)
    return mangas


def interactive(mangas, open_browser=True):
    """Show the menu until the user closes it."""
    # The dragon plays its short idle loop here, then holds still while the
    # menu prompt waits for input. It does not read keys.
    dragon.animate()
    ui_banner = ui.banner()
    print(ui_banner)
    print(ui.dim(f"Tracking {len(mangas)} manga. Tip: run 'python checker.py --help' for commands."))
    while True:
        print()
        print("  " + ui.menu_text())
        try:
            choice = input("\n" + ui.accent("Choose an option: ")).strip().lower()
        except (EOFError, KeyboardInterrupt):
            print()
            return 0
        action = ui.ACTIONS.get(choice)
        if action == "close":
            print(ui.success("Goodbye!"))
            return 0
        if not action:
            print(ui.warn("Please choose a number from the menu."))
            continue
        try:
            mangas = run_action(action, mangas, open_browser=open_browser)
        except KeyboardInterrupt:
            print("\n" + ui.warn("Cancelled."))
        except Exception as exc:  # keep the menu alive after a problem
            print(ui.error(f"Something went wrong: {exc}"))


def main(argv=None):
    args = build_parser().parse_args(argv)
    if args.offline:
        os.environ[cloud.OFFLINE_ENV] = "1"
    open_browser = not args.no_browser

    storage.ensure_dirs()
    mangas = storage.load_mangas()

    if not mangas and args.command in (None, "all", "new", "save", "current", "delete", "rate"):
        print(ui.banner())
        print(ui.info("First run: let's set up your list."))
        mangas = personalize.setup()
        if args.command is None:
            return interactive(mangas, open_browser=open_browser)

    if args.command is None:
        return interactive(mangas, open_browser=open_browser)

    if args.command == "saved" or args.command == "add":
        run_action(args.command, mangas, open_browser=open_browser)
        return 0
    if args.command == "primer":
        personalize.setup(mangas)
        return 0
    run_action(args.command, mangas, open_browser=open_browser)
    return 0


if __name__ == "__main__":
    sys.exit(main())

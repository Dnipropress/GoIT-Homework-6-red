"""Рекурсивне кольорове відображення структури директорії."""

import sys
from pathlib import Path

from colorama import Fore, Style, init


def print_tree(directory: Path, prefix: str = "") -> None:
    try:
        entries = sorted(directory.iterdir(), key=lambda item: (item.is_file(), item.name.lower()))
    except OSError as error:
        print(f"{prefix}{Fore.RED}[неможливо прочитати: {error}]{Style.RESET_ALL}")
        return

    for index, entry in enumerate(entries):
        is_last = index == len(entries) - 1
        connector = "└── " if is_last else "├── "
        continuation = "    " if is_last else "│   "
        if entry.is_dir():
            print(f"{prefix}{connector}{Fore.BLUE}{entry.name}/{Style.RESET_ALL}")
            print_tree(entry, prefix + continuation)
        else:
            print(f"{prefix}{connector}{Fore.GREEN}{entry.name}{Style.RESET_ALL}")


def main() -> int:
    init(autoreset=True)
    if len(sys.argv) != 2:
        print("Використання: python hw03.py <шлях-до-директорії>")
        return 1

    root = Path(sys.argv[1]).expanduser()
    if not root.exists():
        print(f"Шлях не існує: {root}")
        return 1
    if not root.is_dir():
        print(f"Це не директорія: {root}")
        return 1

    print(f"{Fore.BLUE}{root.resolve()}{Style.RESET_ALL}")
    print_tree(root)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

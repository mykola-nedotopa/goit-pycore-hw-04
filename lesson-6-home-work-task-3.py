# hw03.py
from __future__ import annotations

import sys
from pathlib import Path

from colorama import Fore, Style, init


def print_tree(root: Path, prefix: str = "") -> None:
    items = sorted(root.iterdir(), key=lambda p: (p.is_file(), p.name.lower()))
    for idx, item in enumerate(items):
        is_last = idx == len(items) - 1
        branch = "└── " if is_last else "├── "
        next_prefix = prefix + ("    " if is_last else "│   ")

        if item.is_dir():
            print(prefix + branch + Fore.CYAN + item.name + Style.RESET_ALL)
            print_tree(item, next_prefix)
        else:
            print(prefix + branch + Fore.GREEN + item.name + Style.RESET_ALL)


def main() -> None:
    init(autoreset=True)

    if len(sys.argv) < 2:
        print("Помилка: вкажи шлях до директорії. Приклад: python hw03.py C:\\path\\to\\dir")
        return

    path = Path(sys.argv[1])

    if not path.exists():
        print("Помилка: шлях не існує.")
        return
    if not path.is_dir():
        print("Помилка: вказаний шлях не є директорією.")
        return

    print(Fore.CYAN + path.name + Style.RESET_ALL)
    print_tree(path)


if __name__ == "__main__":
    main()
from __future__ import annotations

from pathlib import Path
from typing import Dict, List, Union


def get_cats_info(path: Union[str, Path]) -> List[Dict[str, str]]:
    """
    Читає файл котів і повертає список словників:
    [{"id": "...", "name": "...", "age": "..."}]
    """
    path = Path(path)
    cats: List[Dict[str, str]] = []

    try:
        with path.open("r", encoding="utf-8") as f:
            for line in f:
                line = line.strip()
                if not line:
                    continue

                parts = line.split(",")
                if len(parts) != 3:
                    continue

                cat_id, name, age = (p.strip() for p in parts)
                cats.append({"id": cat_id, "name": name, "age": age})

    except (FileNotFoundError, OSError):
        return []

    return cats


if __name__ == "__main__":
    print(get_cats_info("cats_file.txt"))
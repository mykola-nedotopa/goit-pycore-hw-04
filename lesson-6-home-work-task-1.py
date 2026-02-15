from __future__ import annotations

from pathlib import Path
from typing import Tuple, Union


def total_salary(path: Union[str, Path]) -> Tuple[int, int]:
    """
    Повертає (total, average) для зарплат у файлі.
    Невалідні рядки пропускає. Якщо файл порожній/немає валідних зарплат -> average = 0.
    """
    path = Path(path)
    total = 0
    count = 0

    try:
        with path.open("r", encoding="utf-8") as f:
            for line in f:
                line = line.strip()
                if not line:
                    continue

                # очікуємо "Name,3000"
                parts = line.split(",")
                if len(parts) != 2:
                    continue

                _, salary_str = parts[0].strip(), parts[1].strip()
                try:
                    salary = int(salary_str)
                except ValueError:
                    continue

                total += salary
                count += 1

    except FileNotFoundError:
        # обробка випадку, коли файл відсутній :contentReference[oaicite:3]{index=3}
        return (0, 0)
    except OSError:
        # файл може бути “пошкоджений/недоступний” :contentReference[oaicite:4]{index=4}
        return (0, 0)

    average = total // count if count else 0
    return total, average


if __name__ == "__main__":
    total, avg = total_salary("salary_file.txt")
    print(f"Загальна сума заробітної плати: {total}, Середня заробітна плата: {avg}")
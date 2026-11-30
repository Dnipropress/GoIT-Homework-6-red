"""Обчислення загальної та середньої зарплати з CSV-подібного файла."""


def total_salary(path):
    total = 0
    count = 0
    try:
        with open(path, "r", encoding="utf-8") as file:
            for line_number, line in enumerate(file, start=1):
                line = line.strip()
                if not line:
                    continue
                try:
                    _name, salary_text = line.split(",")
                    salary = int(salary_text)
                except ValueError as error:
                    raise ValueError(f"Некоректний рядок {line_number}: {line!r}") from error
                total += salary
                count += 1
    except OSError as error:
        print(f"Не вдалося прочитати файл: {error}")
        return 0, 0

    return (total, total / count) if count else (0, 0)


if __name__ == "__main__":
    import sys

    if len(sys.argv) != 2:
        print("Використання: python task1_salary.py <файл>")
    else:
        total, average = total_salary(sys.argv[1])
        print(f"Загальна сума: {total}; середня зарплата: {average}")

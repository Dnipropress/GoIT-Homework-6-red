"""Зчитування інформації про котів із текстового файла."""


def get_cats_info(path):
    cats = []
    try:
        with open(path, "r", encoding="utf-8") as file:
            for line_number, line in enumerate(file, start=1):
                line = line.strip()
                if not line:
                    continue
                parts = line.split(",")
                if len(parts) != 3 or not all(parts):
                    raise ValueError(f"Некоректний рядок {line_number}: {line!r}")
                cat_id, name, age = parts
                cats.append({"id": cat_id, "name": name, "age": age})
    except OSError as error:
        print(f"Не вдалося прочитати файл: {error}")
        return []
    return cats


if __name__ == "__main__":
    import sys

    if len(sys.argv) != 2:
        print("Використання: python task2_cats.py <файл>")
    else:
        print(get_cats_info(sys.argv[1]))

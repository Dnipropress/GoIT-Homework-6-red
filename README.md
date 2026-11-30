# Домашнє завдання з Python

## Файли

- `task1_salary.py` — `total_salary(path)` читає зарплати та повертає суму й середнє.
- `task2_cats.py` — `get_cats_info(path)` повертає список словників про котів.
- `hw03.py` — показує дерево директорій; папки сині, файли зелені.
- `assistant_bot.py` — консольний бот із командами `hello`, `add`, `change`, `phone`, `all`, `close` та `exit`.

## Встановлення для перегляду дерева директорій (Windows)

```powershell
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
python hw03.py C:\шлях\до\директорії
```

Для інших скриптів передайте шлях до текстового файла:

```powershell
python task1_salary.py salaries.txt
python task2_cats.py cats.txt
python assistant_bot.py
```

Формат зарплат: `Ім'я,сума` на кожному рядку. Формат котів: `id,ім'я,вік`.

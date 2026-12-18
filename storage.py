import json
import os

FILE = "grades.json"


def load_data():
    if not os.path.exists(FILE):
        return []
    try:
        with open(FILE, "r", encoding="utf-8") as f:
            data = json.load(f)
        return data if isinstance(data, list) else []
    except (json.JSONDecodeError, OSError):
        print("Внимание: файл данных повреждён, начинаем с пустого журнала.")
        return []


def save_data(students):
    try:
        with open(FILE, "w", encoding="utf-8") as f:
            json.dump(students, f, ensure_ascii=False, indent=4)
    except OSError:
        print("Ошибка: не удалось сохранить файл.")

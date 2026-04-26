
from pathlib import Path
from datetime import datetime
import json

# Определяем путь к файлу данных
DATA_DIR = Path(__file__).parent / "data"
DATA_FILE = DATA_DIR / "notes.json"

def init_storage():
    # Создаёт папку data и файл notes.json, если их нет
    DATA_DIR.mkdir(exist_ok=True)
    if not DATA_FILE.exists():
        with open(DATA_FILE, "w", encoding="utf-8") as f:
            json.dump([], f, ensure_ascii=False, indent=2)

def load_notes():
    # Загружает все заметки из JSON-файла
    with open(DATA_FILE, "r", encoding="utf-8") as f:
        return json.load(f)

def save_notes(notes):
    # Сохраняет заметки в JSON-файл
    with open(DATA_FILE, "w", encoding="utf-8") as f:
        json.dump(notes, f, ensure_ascii=False, indent=2)

def create_note():
    # Создаёт новую заметку с автоматической датой
    print("\n--- Создание новой заметки ---")

    title = input("Введите заголовок заметки: ").strip()
    while not title:
        title = input("Заголовок не может быть пустым. Введите заголовок: ").strip()

    content = input("Введите текст заметки: ").strip()
    while not content:
        content = input("Текст заметки не может быть пустым. Введите текст: ").strip()

    # Автоматическая дата и время
    now = datetime.now()
    date_str = now.strftime("%d.%m.%Y")
    time_str = now.strftime("%H:%M:%S")
    full_datetime = now.strftime("%d.%m.%Y %H:%M:%S")

    # Формируем заметку
    note = {
        "id": int(now.timestamp()),
        "title": title,
        "content": content,
        "date": date_str,
        "time": time_str,
        "full_datetime": full_datetime
    }

    # Загружаем существующие заметки и добавляем новую
    notes = load_notes()
    notes.append(note)
    save_notes(notes)

    print(f"\nЗаметка успешно создана!")
    print(f"   Дата: {date_str}")
    print(f"   Время: {time_str}\n")

def show_all_notes():
    # Показывает все заметки в красивом виде
    notes = load_notes()

    if not notes:
        print("\nУ вас пока нет заметок. Создайте первую заметку (пункт 1).\n")
        return

    print("\n" + "=" * 70)
    print("                     ВСЕ ЗАМЕТКИ")
    print("=" * 70)

    for i, note in enumerate(notes, 1):
        print(f"\nЗАМЕТКА #{i}")
        print(f"    Дата: {note['date']}")
        print(f"    Время: {note['time']}")
        print(f"    Заголовок: {note['title']}")
        print(f"    Текст: {note['content']}")
        print("-" * 70)

    print(f"\nВсего заметок: {len(notes)}\n")

def find_notes_by_date():
    # Ищет заметки по дате
    print("\n--- Поиск заметок по дате ---")

    date_input = input("Введите дату в формате ДД.ММ.ГГГГ: ").strip()

    # Проверка формата даты
    try:
        datetime.strptime(date_input, "%d.%m.%Y")
    except ValueError:
        print("Ошибка: неверный формат даты. Используйте ДД.ММ.ГГГГ (например, 13.04.2025)\n")
        return

    notes = load_notes()
    found_notes = [note for note in notes if note["date"] == date_input]

    if not found_notes:
        print(f"\nЗаметок за {date_input} не найдено.\n")
        return

    print(f"\n{'=' * 70}")
    print(f"      ЗАМЕТКИ ЗА {date_input}")
    print("=" * 70)

    for i, note in enumerate(found_notes, 1):
        print(f"\nЗАМЕТКА #{i}")
        print(f"    Время: {note['time']}")
        print(f"    Заголовок: {note['title']}")
        print(f"    Текст: {note['content']}")
        print("-" * 70)

    print(f"\nНайдено заметок: {len(found_notes)}\n")

def main():
    # Главное меню программы
    init_storage()

    while True:
        print("\n" + "=" * 50)
        print("          ДНЕВНИК ЗАМЕТОК")
        print("=" * 50)
        print("1. Создать новую заметку")
        print("2. Показать все заметки")
        print("3. Найти заметку по дате")
        print("4. Выход")
        choice = input("Ваш выбор: ").strip()
        if choice == "1":
            create_note()
        elif choice == "2":
            show_all_notes()
        elif choice == "3":
            find_notes_by_date()
        elif choice == "4":
            print("\nДо свидания!\n")
            break
        else:
            print("Ошибка: выберите 1, 2, 3 или 4.")


if __name__ == "__main__":
    main()
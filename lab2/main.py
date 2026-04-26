
from pathlib import Path
from datetime import datetime

# Определяем путь к файлу данных (рядом с программой, в папке data)
DATA_DIR = Path(__file__).parent / "data"
DATA_FILE = DATA_DIR / "journal.txt"


def init_journal():
    # Создаём папку data, если её нет, и файл журнала, если отсутствует
    DATA_DIR.mkdir(exist_ok=True)
    if not DATA_FILE.exists():
        DATA_FILE.touch()


def is_valid_date(date_str):
    # Проверяет корректность даты в формате ГГГГ-ММ-ДД
    try:
        datetime.strptime(date_str, "%Y-%m-%d")
        return True
    except ValueError:
        return False


def add_record():
    # Добавляет новую запись в журнал.
    print("\n--- Добавление новой записи ---")

    # Ввод и проверка даты
    while True:
        date_str = input("Введите дату (ГГГГ-ММ-ДД): ").strip()
        if is_valid_date(date_str):
            break
        print("Ошибка: неверный формат даты. Используйте ГГГГ-ММ-ДД (например, 2025-04-13).")

    # Ввод текста наблюдения
    text = input("Введите текст наблюдения: ").strip()
    while not text:
        text = input("Текст не может быть пустым. Введите текст: ").strip()

    # Ввод и проверка оценки (1-10)
    while True:
        try:
            rating = int(input("Введите оценку (1-10): ").strip())
            if 1 <= rating <= 10:
                break
            print("Ошибка: оценка должна быть от 1 до 10.")
        except ValueError:
            print("Ошибка: введите целое число.")

    # Сохранение в файл
    with open(DATA_FILE, "a", encoding="utf-8") as f:
        f.write(f"{date_str} | {rating} | {text}\n")

    print("Запись успешно добавлена!")


def show_all_records():
    # Показывает все записи в виде таблицы + статистика
    if not DATA_FILE.exists() or DATA_FILE.stat().st_size == 0:
        print("\nЖурнал пуст. Добавьте первую запись.\n")
        return

    records = []
    with open(DATA_FILE, "r", encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            if not line:
                continue
            parts = line.split(" | ")
            if len(parts) == 3:
                date_str, rating_str, text = parts
                try:
                    rating = int(rating_str)
                    records.append((date_str, rating, text))
                except ValueError:
                    # Если файл повреждён, пропускаем строку
                    continue

    if not records:
        print("\nНет корректных записей для отображения.\n")
        return

    print("\n--- Все записи ---")

    # Определяем ширину столбцов
    max_date_len = max(len("Дата"), max(len(r[0]) for r in records))
    max_rating_len = max(len("Оценка"), max(len(str(r[1])) for r in records))
    max_text_len = max(len("Текст"), max(len(r[2]) for r in records))

    # Формируем разделители
    sep = "+" + "-" * (max_date_len + 2) + "+" + "-" * (max_rating_len + 2) + "+" + "-" * (max_text_len + 2) + "+"

    # Шапка таблицы
    print(sep)
    print(f"| {'Дата':<{max_date_len}} | {'Оценка':<{max_rating_len}} | {'Текст':<{max_text_len}} |")
    print(sep)

    # Данные
    for date_str, rating, text in records:
        print(f"| {date_str:<{max_date_len}} | {rating:<{max_rating_len}} | {text:<{max_text_len}} |")
    print(sep)

    # Статистика
    total = len(records)
    avg_rating = sum(r[1] for r in records) / total
    print(f"\nСтатистика:")
    print(f"   Всего записей: {total}")
    print(f"   Средняя оценка: {avg_rating:.2f}\n")


def clear_journal():
    # Очищает содержимое журнала (удаляет файл и создаёт новый пустой)
    if DATA_FILE.exists():
        DATA_FILE.unlink()  # удаляем файл
    DATA_FILE.touch()       # создаём новый пустой
    print("\nЖурнал очищен.\n")


def main():
    # Главное меню программы
    init_journal()

    while True:
        print("\n" + "=" * 40)
        print("        ЖУРНАЛ НАБЛЮДЕНИЙ")
        print("=" * 40)
        print("1. Добавить запись")
        print("2. Показать все записи")
        print("3. Очистить журнал")
        print("4. Выход")

        choice = input("Ваш выбор: ").strip()

        if choice == "1":
            add_record()
        elif choice == "2":
            show_all_records()
        elif choice == "3":
            clear_journal()
        elif choice == "4":
            print("\nДо свидания!\n")
            break
        else:
            print("Ошибка: выберите 1, 2, 3 или 4.")


if __name__ == "__main__":
    main()
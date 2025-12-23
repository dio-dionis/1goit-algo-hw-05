import sys
from pathlib import Path


def parse_log_line(line: str) -> dict | None:
    """
    Парсить один рядок логу.
    Очікуваний формат:
    YYYY-MM-DD HH:MM:SS LEVEL Message
    """
    parts = line.strip().split(" ", 3)

    if len(parts) < 4:
        return None

    date, time, level, message = parts
    return {
        "date": date,
        "time": time,
        "level": level.upper(),
        "message": message
    }


def load_logs(file_path: str) -> list:
    """Завантажує та парсить лог-файл"""
    logs = []

    try:
        with open(file_path, "r", encoding="utf-8") as file:
            for line in file:
                parsed = parse_log_line(line)
                if parsed:
                    logs.append(parsed)
    except FileNotFoundError:
        print(f"❌ Файл не знайдено: {file_path}")
        sys.exit(1)
    except OSError as e:
        print(f"❌ Помилка читання файлу: {e}")
        sys.exit(1)

    return logs


def filter_logs_by_level(logs: list, level: str) -> list:
    """Фільтрує логи за рівнем логування"""
    level = level.upper()
    return list(filter(lambda log: log["level"] == level, logs))


def count_logs_by_level(logs: list) -> dict:
    """Підраховує кількість логів для кожного рівня"""
    counts = {}

    for log in logs:
        level = log["level"]
        counts[level] = counts.get(level, 0) + 1

    return counts


def display_log_counts(counts: dict):
    """Виводить статистику у вигляді таблиці"""
    print("\nРівень логування | Кількість")
    print("-----------------|----------")

    for level, count in counts.items():
        print(f"{level:<16} | {count}")


def main():
    if len(sys.argv) < 2:
        print("❗ Використання: python main.py path/to/logfile.log [level]")
        sys.exit(1)

    file_path = sys.argv[1]
    level_filter = sys.argv[2] if len(sys.argv) > 2 else None

    logs = load_logs(file_path)

    counts = count_logs_by_level(logs)
    display_log_counts(counts)

    if level_filter:
        filtered_logs = filter_logs_by_level(logs, level_filter)

        print(f"\nДеталі логів для рівня '{level_filter.upper()}':")
        for log in filtered_logs:
            print(f"{log['date']} {log['time']} - {log['message']}")


if __name__ == "__main__":
    main()
# python hw3/main.py hw3/logfile.log ERROR
# python hw3/main.py hw3/logfile.log INFO
# python hw3/main.py hw3/logfile.log          # показати всі рівні
# python hw3/main.py hw3/logfile.log WARNING
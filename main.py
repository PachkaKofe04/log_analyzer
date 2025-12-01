import argparse
import os
import re
from collections import Counter
from typing import Optional, Tuple

DEFAULT_INPUT_FILE = "sample.log"
DEFAULT_OUTPUT_FILE = "report.txt"

LEVELS = ["ERROR", "WARNING", "WARN", "INFO", "DEBUG"]


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Log Analyzer: простая утилита для анализа логов."
    )
    parser.add_argument(
        "-i",
        "--input",
        default=DEFAULT_INPUT_FILE,
        help=f"Путь к входному лог-файлу (по умолчанию {DEFAULT_INPUT_FILE})",
    )
    parser.add_argument(
        "-o",
        "--output",
        default=DEFAULT_OUTPUT_FILE,
        help=f"Путь к файлу отчёта (по умолчанию {DEFAULT_OUTPUT_FILE})",
    )
    return parser.parse_args()


def detect_level_and_message(line: str) -> Tuple[str, str]:
    """
    Пытаемся найти уровень лога в строке.
    Возвращаем (level, message).
    Если уровень не найден, level == 'OTHER'.
    """
    for level in LEVELS:
        # Ищем слово уровня как отдельное слово
        if re.search(rf"\b{level}\b", line):
            # сообщение после уровня, если получится
            parts = re.split(rf"\b{level}\b", line, maxsplit=1)
            msg = parts[1].strip() if len(parts) > 1 else line.strip()
            # Нормализуем WARNING/WARN
            norm_level = "WARNING" if level == "WARN" else level
            return norm_level, msg

    return "OTHER", line.strip()


def analyze_log(lines: list[str]) -> dict:
    """
    Основная логика анализа.
    Возвращает словарь с результатами.
    """
    total_lines = len(lines)
    level_counter: Counter[str] = Counter()
    error_messages: Counter[str] = Counter()

    first_timestamp: Optional[str] = None
    last_timestamp: Optional[str] = None

    # грубый паттерн для таймстампа вида "YYYY-MM-DD HH:MM:SS"
    ts_pattern = re.compile(r"^\d{4}-\d{2}-\d{2}\s+\d{2}:\d{2}:\d{2}")

    for line in lines:
        line = line.rstrip("\n")
        if not line.strip():
            continue

        # таймстамп (если есть)
        m = ts_pattern.match(line)
        if m:
            ts = m.group(0)
            if first_timestamp is None:
                first_timestamp = ts
            last_timestamp = ts

        level, msg = detect_level_and_message(line)
        level_counter[level] += 1

        if level == "ERROR":
            error_messages[msg] += 1

    return {
        "total_lines": total_lines,
        "level_counter": level_counter,
        "error_messages": error_messages,
        "first_timestamp": first_timestamp,
        "last_timestamp": last_timestamp,
    }


def load_lines(path: str) -> list[str]:
    if not os.path.exists(path):
        print(f"[!] Файл {path} не найден.")
        return []
    with open(path, "r", encoding="utf-8") as f:
        return f.readlines()


def save_report(path: str, input_path: str, data: dict) -> None:
    total = data["total_lines"]
    level_counter: Counter[str] = data["level_counter"]
    error_messages: Counter[str] = data["error_messages"]
    first_ts = data["first_timestamp"]
    last_ts = data["last_timestamp"]

    with open(path, "w", encoding="utf-8") as f:
        f.write("=== Log Analyzer Report ===\n")
        f.write(f"Исходный файл: {input_path}\n")
        f.write(f"Всего строк:   {total}\n\n")

        f.write("Строк по уровням:\n")
        for level in ["ERROR", "WARNING", "INFO", "DEBUG", "OTHER"]:
            count = level_counter.get(level, 0)
            f.write(f"  {level:7}: {count}\n")

        f.write("\n")

        if first_ts or last_ts:
            f.write("Временной диапазон:\n")
            f.write(f"  c: {first_ts or 'не найдено'}\n")
            f.write(f"  по: {last_ts or 'не найдено'}\n\n")

        if error_messages:
            f.write("Топ ошибок:\n")
            for i, (msg, cnt) in enumerate(error_messages.most_common(5), start=1):
                f.write(f"{i}) {msg} — {cnt} раз(а)\n")
        else:
            f.write("Ошибок уровня ERROR не найдено.\n")


def main() -> None:
    print("=== Log Analyzer ===")
    args = parse_args()

    input_path = args.input
    output_path = args.output

    print(f"Входной файл:  {input_path}")
    print(f"Файл отчёта:   {output_path}")

    lines = load_lines(input_path)
    if not lines:
        print("[!] Нет данных для обработки.")
        return

    data = analyze_log(lines)
    save_report(output_path, input_path, data)

    print("\nГотово. Отчёт сохранён в", output_path)


if __name__ == "__main__":
    main()

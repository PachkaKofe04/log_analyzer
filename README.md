Log Analyzer

Консольный инструмент для анализа лог-файлов.
Позволяет подсчитать количество сообщений разных уровней (ERROR, WARNING, INFO, DEBUG), определить временной диапазон лога и выделить самые частые ошибки.


Возможности:
1) читает лог-файл построчно;
2) определяет уровень лог-сообщения (ERROR / WARNING / INFO / DEBUG / OTHER);
3) подсчитывает количество строк каждого уровня;
4) находит временной диапазон (первая и последняя метка времени);
5) строит топ самых частых ошибок;
6) формирует отчёт в удобном текстовом виде.



Формат входного файла

Обычный текстовый файл в UTF-8, например:
2025-01-01 10:00:01 INFO  Server started
2025-01-01 10:02:00 ERROR Failed to connect to database
2025-01-01 10:02:05 ERROR Failed to connect to database
2025-01-01 10:04:22 ERROR User 123 unauthorized
Some random line

Запуск

1) Клонировать репозиторий:

git clone <URL_РЕПОЗИТОРИЯ>
cd Log_analyzer

2) Создаем виртуальное окружение
Через терминал: python -m venv .venv
либо в VS Code нажмите Ctrl+Shift+P, далее в строке введите: Python: Create Environment

3) Активируем окружение и устанавливаем зависимости: 
.\.venv\Scripts\Activate.ps1 (если сразу не активировалось)

4) Запускаем main.py (в терминале python main.py)/ Допустимо с указанием своих файлов: python main.py --input my_log.log --output my_report.txt (Где файл my_log.log создается в корневой папке, my_report.txt название конечного файла, который создастся самостоятельно с ответом.)
P.S. либо коротко: python main.py -i my_log.log -o my_report.txt


Пример отчета:
=== Log Analyzer Report ===
Исходный файл: sample.log
Всего строк:   9

Строк по уровням:
  ERROR  : 3
  WARNING: 1
  INFO   : 3
  DEBUG  : 1
  OTHER  : 1

Временной диапазон:
  c: 2025-01-01 10:00:01
  по: 2025-01-01 10:05:00

Топ ошибок:
1) Failed to connect to database — 2 раз(а)
2) User 123 unauthorized — 1 раз(а)

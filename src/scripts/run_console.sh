#!/usr/bin/env bash
# Запуск консольного приложения.
# Запуск: ./scripts/run_console.sh
# Опционально: ./scripts/run_console.sh data/graphs/graph_1.txt
#   — если передан путь, консоль сразу загрузит этот граф.

set -euo pipefail

# переходим в корень проекта
cd "$(dirname "$0")/.."

# проверяем, что точка входа существует
if [ ! -f src/console/main.py ]; then
    echo "Ошибка: src/console/main.py не найден." >&2
    echo "Сначала реализуйте консольное приложение (Part 5)." >&2
    exit 1
fi

# если передан путь к графу — прокидываем как аргумент
if [ "$#" -gt 0 ]; then
    exec python -m src.console.main "$@"
else
    exec python -m src.console.main
fi
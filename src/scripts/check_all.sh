#!/usr/bin/env bash
# Полная проверка проекта: линтер + тесты.
# Запуск: ./scripts/check_all.sh
# Возвращает 0 при успехе, ненулевой код при любой ошибке.

set -euo pipefail

# переходим в корень проекта независимо от того, откуда запустили
cd "$(dirname "$0")/.."

# цвета (отключаются, если не TTY)
if [ -t 1 ]; then
    RED=$'\033[0;31m'
    GREEN=$'\033[0;32m'
    YELLOW=$'\033[0;33m'
    NC=$'\033[0m'
else
    RED=""; GREEN=""; YELLOW=""; NC=""
fi

fail=0

step() {
    echo
    echo "${YELLOW}>>> $1${NC}"
}

# ---------- 1. ruff ----------
step "ruff check src/"
if command -v ruff >/dev/null 2>&1; then
    if ruff check src/; then
        echo "${GREEN}ruff: OK${NC}"
    else
        echo "${RED}ruff: FAILED${NC}"
        fail=1
    fi
else
    echo "${YELLOW}ruff не установлен — пропускаю (pip install ruff)${NC}"
fi

# ---------- 2. pytest ----------
step "pytest src/"
if command -v pytest >/dev/null 2>&1; then
    if pytest src/ -q; then
        echo "${GREEN}pytest: OK${NC}"
    else
        echo "${RED}pytest: FAILED${NC}"
        fail=1
    fi
else
    echo "${RED}pytest не установлен — это критично (pip install pytest)${NC}"
    fail=1
fi

# ---------- итог ----------
echo
if [ "$fail" -eq 0 ]; then
    echo "${GREEN}=== Все проверки пройдены ===${NC}"
    exit 0
else
    echo "${RED}=== Есть ошибки, см. вывод выше ===${NC}"
    exit 1
fi
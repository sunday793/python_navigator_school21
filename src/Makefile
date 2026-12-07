.PHONY: all clean test s21_graph s21_graph_algorithms s21_containers console lint check

all: s21_graph s21_graph_algorithms s21_containers

s21_graph:
	@echo "s21_graph: Python package in src/s21_graph"

s21_graph_algorithms:
	@echo "s21_graph_algorithms: Python package in src/s21_graph_algorithms"

s21_containers:
	@echo "s21_containers: Python package in src/s21_containers"

console:
	./scripts/run_console.sh

test:
	pytest src/

lint:
	ruff check src/

check:
	./scripts/check_all.sh

clean:
	find . -type d -name __pycache__ -exec rm -rf {} +
	find . -type d -name .pytest_cache -exec rm -rf {} +
	find . -type d -name .ruff_cache -exec rm -rf {} +
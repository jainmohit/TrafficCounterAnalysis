.PHONY: help install install-dev run test test-coverage lint format clean

help:
	@echo "Traffic Counter Analysis - Available Commands"
	@echo "=============================================="
	@echo ""
	@echo "Development:"
	@echo "  make install       - Install production dependencies"
	@echo "  make install-dev   - Install development dependencies"
	@echo "  make run           - Run CLI with sample data"
	@echo ""
	@echo "Testing:"
	@echo "  make test          - Run unit tests"
	@echo "  make test-coverage - Run tests with coverage report"
	@echo ""
	@echo "Code Quality:"
	@echo "  make lint          - Run linters (flake8, mypy)"
	@echo "  make format        - Format code (black, isort)"
	@echo ""
	@echo "Cleanup:"
	@echo "  make clean         - Remove generated files"

install:
	pip install -r requirements.txt

install-dev: install
	pip install pytest pytest-cov black flake8 mypy isort

run:
	python -m src.cli sample_data.txt

test:
	pytest -v

test-coverage:
	pytest -v --cov=src --cov-report=term-missing --cov-report=html --cov-report=xml

lint:
	@echo "Running flake8..."
	flake8 src tests --max-line-length=100 --exclude=__pycache__
	@echo "Running mypy..."
	mypy src --ignore-missing-imports

format:
	@echo "Running black..."
	black src tests --line-length=100
	@echo "Running isort..."
	isort src tests --profile black

clean:
	@echo "Cleaning up..."
	find . -type d -name "__pycache__" -exec rm -rf {} + 2>/dev/null || true
	find . -type d -name "*.egg-info" -exec rm -rf {} + 2>/dev/null || true
	find . -type f -name "*.pyc" -delete
	find . -type f -name "*.pyo" -delete
	find . -type f -name "*.log" -delete
	rm -rf htmlcov/ .pytest_cache/ .coverage .mypy_cache/ dist/ build/
	@echo "Cleanup complete!"

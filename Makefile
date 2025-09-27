# Makefile for Panadería Product Management System

.PHONY: help install test run migrate create-migration clean

# Default target
help:
	@echo "Available commands:"
	@echo "  install          - Install dependencies"
	@echo "  test            - Run all tests"
	@echo "  run             - Run the FastAPI application"
	@echo "  migrate         - Run database migrations"
	@echo "  create-migration - Create a new migration"
	@echo "  clean           - Clean up temporary files"

# Install dependencies
install:
	pip install -r requirements.txt

# Run tests
test:
	pytest tests/ -v --tb=short

# Run tests with coverage
test-coverage:
	pytest tests/ -v --cov=app --cov-report=html --cov-report=term

# Run the FastAPI application
run:
	uvicorn app.main:app --host 0.0.0.0 --port 8000 --reload

# Run database migrations
migrate:
	alembic upgrade head

# Create a new migration
create-migration:
	@read -p "Enter migration message: " message; \
	alembic revision --autogenerate -m "$$message"

# Clean up temporary files
clean:
	find . -type f -name "*.pyc" -delete
	find . -type d -name "__pycache__" -delete
	rm -rf .pytest_cache
	rm -rf htmlcov
	rm -rf .coverage

# Setup development environment
setup: install
	@echo "Setting up development environment..."
	@echo "Please make sure PostgreSQL is running and create the database:"
	@echo "CREATE DATABASE panaderia_db;"
	@echo "CREATE DATABASE panaderia_test;"
	@echo "Then run: make migrate"

# Run with test data
run-with-data: migrate
	@echo "Running application with sample data..."
	python scripts/seed_data.py
	uvicorn app.main:app --host 0.0.0.0 --port 8000 --reload

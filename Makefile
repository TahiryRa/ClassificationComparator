.PHONY: help install install-dev test lint format clean docker-build docker-up docker-down deploy health-check

help: ## Show this help message
	@echo 'Usage: make [target]'
	@echo ''
	@echo 'Available targets:'
	@grep -E '^[a-zA-Z_-]+:.*?## .*$$' $(MAKEFILE_LIST) | sort | awk 'BEGIN {FS = ":.*?## "}; {printf "  \033[36m%-20s\033[0m %s\n", $$1, $$2}'

install: ## Install production dependencies
	pip install -r requirements-prod.txt

install-dev: ## Install development dependencies
	pip install -r requirements-dev.txt
	pre-commit install

test: ## Run tests
	pytest tests/ -v --cov=. --cov-report=term-missing

test-fast: ## Run tests without coverage
	pytest tests/ -v

lint: ## Run linters
	black --check .
	flake8 .
	isort --check-only .
	mypy .

format: ## Format code
	black .
	isort .

clean: ## Clean build artifacts and cache
	find . -type d -name "__pycache__" -exec rm -rf {} + 2>/dev/null || true
	find . -type f -name "*.pyc" -delete
	find . -type f -name "*.pyo" -delete
	find . -type d -name "*.egg-info" -exec rm -rf {} + 2>/dev/null || true
	rm -rf .pytest_cache .coverage htmlcov/ .mypy_cache/ dist/ build/
	rm -rf logs/*.log

docker-build: ## Build Docker image
	docker-compose build

docker-up: ## Start Docker containers
	docker-compose up -d

docker-down: ## Stop Docker containers
	docker-compose down

docker-logs: ## Show Docker logs
	docker-compose logs -f web

deploy: ## Deploy application (production)
	./deploy.sh

deploy-dev: ## Deploy application (development)
	DEPLOY_ENV=development ./deploy.sh --skip-tests

health-check: ## Run health check
	python health_check.py

run-web: ## Run web interface locally
	streamlit run web_gui.py

run-cli: ## Run CLI example
	python main.py --dataset iris --model logreg --scaling standard

run-gui: ## Run GUI interface
	python main.py --gui

security-check: ## Run security checks
	bandit -r . -f json -o bandit-report.json || true
	safety check || true

update-deps: ## Update dependencies (check for updates)
	pip list --outdated

pre-commit: ## Run pre-commit hooks on all files
	pre-commit run --all-files

init-env: ## Initialize environment (copy .env.example to .env)
	cp -n .env.example .env || true
	@echo "Environment file created. Please edit .env with your configuration."

setup: init-env install-dev ## Complete setup for development
	@echo "Setup complete! Run 'make run-web' to start the application."

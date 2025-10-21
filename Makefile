# BM25 Search Service - Docker-based Makefile
# This Makefile provides all necessary commands to run the service using Docker only
# No local Python environment (.venv) required

.PHONY: help build up down restart logs shell migrate test clean dev prod status

# Default target
help: ## Show this help message
	@echo "BM25 Search Service - Docker Commands"
	@echo "====================================="
	@echo ""
	@echo "Available commands:"
	@awk 'BEGIN {FS = ":.*?## "} /^[a-zA-Z_-]+:.*?## / {printf "  \033[36m%-15s\033[0m %s\n", $$1, $$2}' $(MAKEFILE_LIST)

# Build and run commands
build: ## Build the Docker image
	docker compose build

up: ## Start all services (PostgreSQL, OpenSearch, FastAPI)
	docker compose up -d
	@echo "Services starting... Waiting for health checks..."
	@sleep 10
	@echo "Running database migrations..."
	@make migrate
	@echo "✅ All services are running!"
	@echo "📖 API Documentation: http://localhost:8000/docs"
	@echo "🔍 API Endpoint: http://localhost:8000"

dev: ## Start services in development mode (with hot reload)
	docker compose up -d postgres opensearch
	@sleep 10
	docker compose run --rm -p 8000:8000 app uvicorn app.main:app --host 0.0.0.0 --port 8000 --reload

prod: ## Start services in production mode
	docker compose -f docker-compose.yml up -d

down: ## Stop all services
	docker compose down

restart: ## Restart all services
	docker compose restart

# Database operations
migrate: ## Run database migrations
	docker compose run --rm app alembic upgrade head

migrate-create: ## Create a new migration (usage: make migrate-create MESSAGE="your message")
	docker compose run --rm app alembic revision --autogenerate -m "$(MESSAGE)"

migrate-history: ## Show migration history
	docker compose run --rm app alembic history

migrate-downgrade: ## Downgrade database (usage: make migrate-downgrade REVISION="revision_id")
	docker compose run --rm app alembic downgrade $(REVISION)

# Development and testing
test: ## Run tests
	docker compose run --rm app pytest

test-verbose: ## Run tests with verbose output
	docker compose run --rm app pytest -v

test-coverage: ## Run tests with coverage report
	docker compose run --rm app pytest --cov=app --cov-report=html

shell: ## Open a shell in the app container
	docker compose run --rm app bash

shell-db: ## Open PostgreSQL shell
	docker compose exec postgres psql -U postgres -d bm25_search

# Monitoring and debugging
logs: ## Show logs for all services
	docker compose logs -f

logs-app: ## Show logs for the FastAPI app only
	docker compose logs -f app

logs-db: ## Show logs for PostgreSQL only
	docker compose logs -f postgres

logs-search: ## Show logs for OpenSearch only
	docker compose logs -f opensearch

status: ## Show status of all services
	docker compose ps

# Data management
reset-db: ## Reset database (WARNING: This will delete all data!)
	docker compose down -v
	docker compose up -d postgres opensearch
	@sleep 15
	@make migrate

backup-db: ## Create a database backup
	docker compose exec postgres pg_dump -U postgres bm25_search > backup_$(shell date +%Y%m%d_%H%M%S).sql
	@echo "Database backup created: backup_$(shell date +%Y%m%d_%H%M%S).sql"

# Cleanup commands
clean: ## Remove all containers, networks, and volumes
	docker compose down -v --remove-orphans
	docker system prune -f

clean-images: ## Remove Docker images
	docker compose down --rmi all

clean-all: ## Remove everything (containers, images, volumes, networks)
	docker compose down -v --rmi all --remove-orphans
	docker system prune -af

# Health checks
health: ## Check health of all services
	@echo "Checking service health..."
	@echo "PostgreSQL:"
	@docker compose exec postgres pg_isready -U postgres || echo "❌ PostgreSQL not ready"
	@echo "OpenSearch:"
	@curl -f http://localhost:9200/_cluster/health || echo "❌ OpenSearch not ready"
	@echo "FastAPI:"
	@curl -f http://localhost:8000/health || echo "❌ FastAPI not ready"

# Quick API tests
test-api: ## Test basic API endpoints
	@echo "Testing API endpoints..."
	@echo "Root endpoint:"
	@curl -s http://localhost:8000/ | head -3
	@echo ""
	@echo "Health endpoint:"
	@curl -s http://localhost:8000/health
	@echo ""
	@echo "API documentation available at: http://localhost:8000/docs"

# Development utilities
format: ## Format code using black and isort
	docker compose run --rm app black .
	docker compose run --rm app isort .

lint: ## Run linting checks
	docker compose run --rm app flake8 app/
	docker compose run --rm app mypy app/

install-deps: ## Install additional dependencies (usage: make install-deps PACKAGE="package_name")
	docker compose run --rm app pip install $(PACKAGE)

# Environment setup
env-check: ## Check if required environment variables are set
	@echo "Checking environment..."
	@docker compose config --quiet && echo "✅ Docker Compose configuration is valid" || echo "❌ Docker Compose configuration has issues"

# Documentation
docs: ## Open API documentation in browser
	@echo "Opening API documentation..."
	@open http://localhost:8000/docs || xdg-open http://localhost:8000/docs || echo "Please open http://localhost:8000/docs in your browser"

# Quick start for new users
quickstart: ## Complete setup for new users
	@echo "🚀 BM25 Search Service - Quick Start"
	@echo "===================================="
	@make build
	@make up
	@echo ""
	@echo "✅ Setup complete!"
	@echo "📖 API Documentation: http://localhost:8000/docs"
	@echo "🔍 API Endpoint: http://localhost:8000"
	@echo ""
	@echo "Try these commands:"
	@echo "  make test-api    # Test basic API functionality"
	@echo "  make logs        # View service logs"
	@echo "  make status      # Check service status"

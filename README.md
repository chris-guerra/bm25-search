# BM25 Search Service

A FastAPI-based service that provides BM25 search functionality using OpenSearch for document titles. This service stores document metadata in PostgreSQL and maintains a searchable index in OpenSearch for efficient full-text search.

## Architecture

- **FastAPI**: REST API backend with automatic OpenAPI documentation
- **PostgreSQL**: Document metadata storage with JSONB support
- **OpenSearch**: BM25 search engine for full-text search
- **Docker**: Fully containerized deployment with Docker Compose
- **Make**: Simple command interface for all operations
- **Alembic**: Database migrations management

## Features

- ✅ Full CRUD operations for documents
- ✅ BM25-based search using OpenSearch
- ✅ PostgreSQL for reliable data storage
- ✅ Fully containerized with Docker
- ✅ Make-based command interface
- ✅ Database migrations with Alembic
- ✅ Comprehensive test suite
- ✅ Automatic API documentation
- ✅ Input validation with Pydantic
- ✅ Error handling and logging
- ✅ Health checks and monitoring

## 🚀 **Quick Start**

### **Quick Start (Docker + Make):**
```bash
# Complete setup for new users
make quickstart

# Or step by step:
make build    # Build Docker images
make up       # Start all services
make migrate  # Run database migrations
```

### **What's Included:**
- ✅ **PostgreSQL Database** - Fully configured in Docker
- ✅ **OpenSearch Search Engine** - BM25 search capabilities  
- ✅ **FastAPI Application** - REST API with auto-documentation
- ✅ **Database Migrations** - Automatic schema setup
- ✅ **Health Checks** - Service monitoring
- ✅ **Make Commands** - Simple interface for all operations

### **Access Points:**
- **API**: http://localhost:8000
- **Documentation**: http://localhost:8000/docs
- **ReDoc**: http://localhost:8000/redoc

## Quick Start

### 🐳 **Docker + Make Setup**

```bash
# Clone the repository
git clone <repository-url>
cd bm25-search

# Complete setup for new users (builds, starts, migrates)
make quickstart

# Or step by step:
make build    # Build Docker images
make up       # Start all services
make migrate  # Run database migrations
```

**What's running:**
- ✅ **PostgreSQL Database** - Port 5432
- ✅ **OpenSearch Search Engine** - Port 9200  
- ✅ **FastAPI Application** - Port 8000

**Access the service:**
- **API**: http://localhost:8000
- **Documentation**: http://localhost:8000/docs
- **ReDoc**: http://localhost:8000/redoc

### 📋 **Available Make Commands**

```bash
# Service management
make up          # Start all services
make down        # Stop all services
make restart     # Restart all services
make status      # Show service status
make logs        # View all logs
make health      # Check service health

# Development
make dev         # Start in development mode (hot reload)
make shell       # Open shell in app container
make test        # Run tests
make test-api    # Test API endpoints

# Database operations
make migrate           # Run migrations
make migrate-create    # Create new migration
make migrate-history   # Show migration history
make reset-db         # Reset database (WARNING: deletes data)

# Code quality
make format      # Format code with black/isort
make lint        # Run linting checks

# Cleanup
make clean       # Remove containers and volumes
make clean-all   # Remove everything (containers, images, volumes)
```

### 🔧 **Development Workflow**

For active development:

```bash
# Start services in development mode
make dev

# In another terminal, run tests
make test

# Check logs
make logs-app

# Format code
make format
```

## API Endpoints

### Documents

| Method | Endpoint | Description |
|--------|----------|-------------|
| `POST` | `/api/v1/documents` | Create new document |
| `GET` | `/api/v1/documents/{id}` | Get document by ID |
| `PUT` | `/api/v1/documents/{id}` | Update document |
| `DELETE` | `/api/v1/documents/{id}` | Delete document |
| `GET` | `/api/v1/documents` | List all documents (with pagination) |
| `GET` | `/api/v1/documents/search` | Search documents using BM25 |
| `POST` | `/api/v1/documents/search` | Search documents using BM25 (POST) |

### System

| Method | Endpoint | Description |
|--------|----------|-------------|
| `GET` | `/` | Root endpoint with service info |
| `GET` | `/health` | Health check endpoint |

## API Examples

### Create a Document

```bash
curl -X POST "http://localhost:8000/api/v1/documents" \
     -H "Content-Type: application/json" \
     -d '{
       "title": "Introduction to Machine Learning",
       "metadata": {
         "category": "AI",
         "author": "John Doe",
         "tags": ["machine learning", "AI", "tutorial"]
       }
     }'
```

### Search Documents

```bash
curl -X GET "http://localhost:8000/api/v1/documents/search?query=machine%20learning&limit=10"
```

### Update a Document

```bash
curl -X PUT "http://localhost:8000/api/v1/documents/{document_id}" \
     -H "Content-Type: application/json" \
     -d '{
       "title": "Advanced Machine Learning Techniques",
       "metadata": {
         "category": "AI",
         "author": "Jane Smith",
         "tags": ["machine learning", "AI", "advanced"]
       }
     }'
```

## Development

### 🐳 **Docker-based Development**

### **Run Tests**

```bash
# Run all tests
make test

# Run tests with verbose output
make test-verbose

# Run tests with coverage
make test-coverage
```

### **Code Formatting**

```bash
# Format code using black and isort
make format

# Run linting checks
make lint
```

### **Database Migrations**

```bash
# Create a new migration
make migrate-create MESSAGE="Description of changes"

# Apply migrations
make migrate

# Show migration history
make migrate-history

# Downgrade to specific revision
make migrate-downgrade REVISION="revision_id"
```

### **Development Mode**

For active development with hot reload:

```bash
# Start in development mode
make dev

# This runs the app with --reload flag for hot reloading
```

### **Debugging**

```bash
# Open shell in app container
make shell

# View logs
make logs-app

# Check service health
make health
```

## Environment Variables

Create a `.env` file based on `.env.example`:

```bash
# Database Configuration
DATABASE_URL=postgresql://postgres:postgres@localhost:5432/bm25_search

# OpenSearch Configuration
OPENSEARCH_URL=http://localhost:9200
OPENSEARCH_USERNAME=
OPENSEARCH_PASSWORD=

# Application Configuration
DEBUG=True
LOG_LEVEL=INFO
```

## Docker Services

The `docker-compose.yml` includes:

- **PostgreSQL**: Database server on port 5432
- **OpenSearch**: Search engine on port 9200
- **FastAPI App**: Application server on port 8000

## Project Structure

```
bm25-search/
├── app/
│   ├── api/
│   │   └── documents.py      # Document API endpoints
│   ├── services/
│   │   ├── document_service.py    # Database operations
│   │   └── opensearch_service.py  # Search operations
│   ├── config.py             # Configuration settings
│   ├── database.py           # Database connection
│   ├── main.py              # FastAPI application
│   ├── models.py            # SQLAlchemy models
│   ├── opensearch_client.py # OpenSearch client
│   └── schemas.py           # Pydantic schemas
├── alembic/                 # Database migrations
├── tests/                   # Test suite
├── documentation/          # Project documentation
├── docker-compose.yml      # Docker services
├── Dockerfile             # Application container
├── Makefile               # Make commands for Docker operations
├── pyproject.toml         # Python dependencies
└── README.md              # This file
```

## Troubleshooting

### **Docker Issues**

- **Port conflicts**: Make sure ports 5432, 9200, and 8000 are available
- **Permission issues**: Run `sudo make up` if needed
- **Docker Compose not found**: Try `docker compose up -d` (newer Docker versions)

### **Service Health**

```bash
# Check if all services are healthy
make health

# View service status
make status

# Check logs for issues
make logs
```

### **Database Issues**

```bash
# Reset database (WARNING: deletes all data)
make reset-db

# Check database logs
make logs-db

# Open database shell
make shell-db
```

### **OpenSearch Issues**

```bash
# Check OpenSearch logs
make logs-search

# Test OpenSearch connection
curl http://localhost:9200/_cluster/health
```

### **Application Issues**

```bash
# Check application logs
make logs-app

# Restart application
make restart

# Open shell in app container for debugging
make shell
```

### **Common Solutions**

1. **Services won't start**: Run `make clean` then `make up`
2. **Migration errors**: Run `make reset-db` to start fresh
3. **Port conflicts**: Stop other services using ports 5432, 9200, 8000
4. **Permission issues**: Use `sudo` with make commands

## Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Add tests for new functionality
5. Run the test suite
6. Submit a pull request

## License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.
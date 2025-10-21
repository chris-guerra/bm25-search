# BM25 Search Service

A FastAPI-based service that provides BM25 search functionality using OpenSearch for document titles. This service stores document metadata in PostgreSQL and maintains a searchable index in OpenSearch for efficient full-text search.

## Architecture

- **FastAPI**: REST API backend with automatic OpenAPI documentation
- **PostgreSQL**: Document metadata storage with JSONB support
- **OpenSearch**: BM25 search engine for full-text search
- **Docker**: Containerized deployment with Docker Compose
- **Alembic**: Database migrations management

## Features

- ✅ Full CRUD operations for documents
- ✅ BM25-based search using OpenSearch
- ✅ PostgreSQL for reliable data storage
- ✅ Docker containerization
- ✅ Database migrations with Alembic
- ✅ Comprehensive test suite
- ✅ Automatic API documentation
- ✅ Input validation with Pydantic
- ✅ Error handling and logging

## ✅ **Issue Resolved!**

The SQLAlchemy metadata conflict has been fixed. The service is now ready to run!

### **What was fixed:**
- **SQLAlchemy metadata conflict**: Renamed the database field from `metadata` to `document_metadata` to avoid conflicts with SQLAlchemy's reserved `metadata` attribute
- **Package discovery issues**: Fixed `pyproject.toml` configuration and provided `requirements.txt` as fallback
- **Missing dependencies**: All dependencies now install correctly
- **Port conflicts**: Added fallback to port 8001 if 8000 is busy

### **Ready to use:**
```bash
# Quick start (recommended)
./start-alt.sh

# Or manual setup
source .venv/bin/activate
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

The service will be available at:
- **API**: http://localhost:8000 (or http://localhost:8001 if 8000 is busy)
- **Documentation**: http://localhost:8000/docs
- **ReDoc**: http://localhost:8000/redoc

## Quick Start

### Option 1: Using the startup script (Recommended)

```bash
# Clone the repository
git clone <repository-url>
cd bm25-search

# Run the startup script
./start.sh
```

### Option 2: Using the alternative startup script

If you encounter package discovery issues:

```bash
# Run the alternative startup script
./start-alt.sh
```

### Option 3: Manual setup

1. **Set up virtual environment:**
   ```bash
   python -m venv .venv
   source .venv/bin/activate  # On Windows: .venv\Scripts\activate
   pip install -e .
   ```

2. **Start services with Docker Compose:**
   ```bash
   docker-compose up -d
   ```

3. **Run database migrations:**
   ```bash
   alembic upgrade head
   ```

4. **Start the FastAPI server:**
   ```bash
   uvicorn app.main:app --reload
   ```

The service will be available at:
- **API**: http://localhost:8000
- **Documentation**: http://localhost:8000/docs
- **ReDoc**: http://localhost:8000/redoc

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

### Install Development Dependencies

```bash
pip install -e ".[dev]"
```

### Run Tests

```bash
pytest
```

### Code Formatting

```bash
black .
isort .
```

### Type Checking

```bash
mypy .
```

### Database Migrations

Create a new migration:
```bash
alembic revision --autogenerate -m "Description of changes"
```

Apply migrations:
```bash
alembic upgrade head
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
├── pyproject.toml         # Python dependencies
└── README.md              # This file
```

## Troubleshooting

### Package Installation Issues

If you encounter package discovery errors with `pip install -e .`:

```bash
# Use the alternative startup script
./start-alt.sh

# Or install from requirements.txt directly
pip install -r requirements.txt
```

### Missing Dependencies

If you get import errors for specific packages:

```bash
# Install psycopg2 separately
pip install psycopg2-binary

# Install OpenSearch client
pip install opensearch-py
```

### Docker Issues

- **Docker Compose not found**: Try `docker compose up -d` (newer Docker versions)
- **Port conflicts**: Make sure ports 5432, 9200, and 8000 are available
- **Permission issues**: Run `sudo docker-compose up -d` if needed

### Database Connection Issues

- **PostgreSQL not running**: Start PostgreSQL service or use Docker
- **Database doesn't exist**: Create database `bm25_search` in PostgreSQL
- **Connection string**: Check `DATABASE_URL` in your environment

### OpenSearch Issues

- **OpenSearch not running**: Start OpenSearch service or use Docker
- **Connection refused**: Check `OPENSEARCH_URL` in your environment
- **Index creation failed**: Ensure OpenSearch is fully started before running migrations

For detailed troubleshooting, see [MANUAL_SETUP.md](MANUAL_SETUP.md).

## Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Add tests for new functionality
5. Run the test suite
6. Submit a pull request

## License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.
# BM25 Search Service - Product Requirements Document

## Overview
A FastAPI-based service that provides BM25 search functionality using OpenSearch for document titles. The service will store document metadata in PostgreSQL and maintain a searchable index in OpenSearch.

## Architecture

### Components
1. **FastAPI Backend**: REST API service handling CRUD operations and search requests
2. **PostgreSQL Database**: Stores document metadata and relationships
3. **OpenSearch**: Provides BM25 search capabilities for document titles
4. **Docker**: Containerization for easy deployment and development

### Data Flow
```
Client Request → FastAPI → PostgreSQL (metadata) + OpenSearch (search index) → Response
```

## Technical Specifications

### Database Schema (PostgreSQL)
- **documents** table:
  - `id` (UUID, Primary Key)
  - `title` (VARCHAR, indexed for search)
  - `created_at` (TIMESTAMP)
  - `updated_at` (TIMESTAMP)
  - `metadata` (JSONB, optional additional fields)

### OpenSearch Index
- **Index Name**: `documents`
- **Mapping**: 
  - `title` (text, analyzed for BM25)
  - `document_id` (keyword, for linking to PostgreSQL)
  - `created_at` (date)
  - `updated_at` (date)

### API Endpoints
1. `POST /documents` - Create new document
2. `GET /documents/{id}` - Get document by ID
3. `PUT /documents/{id}` - Update document
4. `DELETE /documents/{id}` - Delete document
5. `GET /documents/search` - Search documents using BM25
6. `GET /documents` - List all documents (with pagination)

## Implementation Steps

### Phase 1: Project Setup
1. Create project structure with proper Python packaging
2. Set up virtual environment and dependencies
3. Create Docker Compose configuration
4. Set up basic FastAPI application structure

### Phase 2: Database Integration
1. Create PostgreSQL models using SQLAlchemy
2. Set up database migrations with Alembic
3. Create database connection and session management
4. Implement CRUD operations for documents

### Phase 3: OpenSearch Integration
1. Set up OpenSearch client
2. Create index mapping and settings for BM25
3. Implement document indexing operations
4. Create search functionality with BM25 scoring

### Phase 4: API Development
1. Create Pydantic models for request/response validation
2. Implement all CRUD endpoints
3. Add search endpoint with query parameters
4. Implement error handling and validation

### Phase 5: Testing & Documentation
1. Create comprehensive test suite
2. Add API documentation with FastAPI's automatic docs
3. Create deployment documentation
4. Update README with usage instructions

## Dependencies
- FastAPI
- SQLAlchemy
- Alembic
- psycopg2-binary
- opensearch-py
- Pydantic
- Docker & Docker Compose
- pytest (testing)

## Security Considerations
- Input validation on all endpoints
- SQL injection prevention through SQLAlchemy ORM
- Rate limiting considerations
- Environment variable management for secrets

## Performance Considerations
- Database indexing on frequently queried fields
- OpenSearch index optimization for BM25
- Connection pooling for database and OpenSearch
- Pagination for large result sets

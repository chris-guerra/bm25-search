# Manual Setup Guide

If you're having issues with the startup scripts, follow these manual steps:

## 1. Set up Virtual Environment

```bash
python -m venv .venv
source .venv/bin/activate  # On Windows: .venv\Scripts\activate
```

## 2. Install Dependencies

**Option A: Using requirements.txt (Recommended)**
```bash
pip install --upgrade pip
pip install -r requirements.txt
```

**Option B: Using pyproject.toml**
```bash
pip install --upgrade pip
pip install -e .
```

## 3. Start Services

**Option A: Using Docker Compose (if available)**
```bash
docker-compose up -d
```

**Option B: Using newer Docker Compose syntax**
```bash
docker compose up -d
```

**Option C: Manual service setup**
- Install PostgreSQL locally
- Install OpenSearch locally
- Update the DATABASE_URL and OPENSEARCH_URL in your environment

## 4. Run Database Migrations

```bash
alembic upgrade head
```

## 5. Start FastAPI Server

```bash
uvicorn app.main:app --reload
```

## Troubleshooting

### Package Installation Issues
If you get package discovery errors, try:
```bash
pip install --no-build-isolation -e .
```

### Missing psycopg2
If you get psycopg2 errors, install it separately:
```bash
pip install psycopg2-binary
```

### Docker Issues
- Make sure Docker is installed and running
- Try `docker compose` instead of `docker-compose`
- Check if ports 5432, 9200, and 8000 are available

### Database Connection Issues
- Make sure PostgreSQL is running
- Check the DATABASE_URL in your environment
- Verify the database exists: `bm25_search`

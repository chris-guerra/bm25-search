import uuid
from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

from app.main import app
from app.database import get_db, Base
from app.models import Document

# Create test database
SQLALCHEMY_DATABASE_URL = "sqlite:///./test.db"
engine = create_engine(SQLALCHEMY_DATABASE_URL, connect_args={"check_same_thread": False})
TestingSessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

def override_get_db():
    try:
        db = TestingSessionLocal()
        yield db
    finally:
        db.close()

app.dependency_overrides[get_db] = override_get_db

client = TestClient(app)

def setup_test_db():
    Base.metadata.create_all(bind=engine)

def teardown_test_db():
    Base.metadata.drop_all(bind=engine)

def test_create_document():
    """Test creating a document."""
    setup_test_db()
    
    document_data = {
        "title": "Test Document",
        "metadata": {"category": "test"}
    }
    
    response = client.post("/api/v1/documents", json=document_data)
    assert response.status_code == 201
    
    data = response.json()
    assert data["title"] == "Test Document"
    assert data["metadata"]["category"] == "test"
    assert "id" in data
    assert "created_at" in data
    assert "updated_at" in data
    
    teardown_test_db()

def test_get_document():
    """Test getting a document by ID."""
    setup_test_db()
    
    # First create a document
    document_data = {"title": "Test Document"}
    create_response = client.post("/api/v1/documents", json=document_data)
    document_id = create_response.json()["id"]
    
    # Then get it
    response = client.get(f"/api/v1/documents/{document_id}")
    assert response.status_code == 200
    
    data = response.json()
    assert data["title"] == "Test Document"
    assert data["id"] == document_id
    
    teardown_test_db()

def test_get_nonexistent_document():
    """Test getting a document that doesn't exist."""
    setup_test_db()
    
    fake_id = str(uuid.uuid4())
    response = client.get(f"/api/v1/documents/{fake_id}")
    assert response.status_code == 404
    
    teardown_test_db()

def test_update_document():
    """Test updating a document."""
    setup_test_db()
    
    # First create a document
    document_data = {"title": "Original Title"}
    create_response = client.post("/api/v1/documents", json=document_data)
    document_id = create_response.json()["id"]
    
    # Then update it
    update_data = {"title": "Updated Title"}
    response = client.put(f"/api/v1/documents/{document_id}", json=update_data)
    assert response.status_code == 200
    
    data = response.json()
    assert data["title"] == "Updated Title"
    assert data["id"] == document_id
    
    teardown_test_db()

def test_delete_document():
    """Test deleting a document."""
    setup_test_db()
    
    # First create a document
    document_data = {"title": "To Be Deleted"}
    create_response = client.post("/api/v1/documents", json=document_data)
    document_id = create_response.json()["id"]
    
    # Then delete it
    response = client.delete(f"/api/v1/documents/{document_id}")
    assert response.status_code == 204
    
    # Verify it's deleted
    get_response = client.get(f"/api/v1/documents/{document_id}")
    assert get_response.status_code == 404
    
    teardown_test_db()

def test_list_documents():
    """Test listing documents."""
    setup_test_db()
    
    # Create some documents
    for i in range(3):
        document_data = {"title": f"Document {i}"}
        client.post("/api/v1/documents", json=document_data)
    
    # List them
    response = client.get("/api/v1/documents?limit=10&offset=0")
    assert response.status_code == 200
    
    data = response.json()
    assert len(data["documents"]) == 3
    assert data["total"] == 3
    
    teardown_test_db()

def test_search_documents():
    """Test searching documents."""
    setup_test_db()
    
    # Create some documents
    documents = [
        {"title": "Python Programming"},
        {"title": "JavaScript Development"},
        {"title": "Python Data Science"},
    ]
    
    for doc_data in documents:
        client.post("/api/v1/documents", json=doc_data)
    
    # Search for Python documents
    response = client.get("/api/v1/documents/search?query=Python")
    assert response.status_code == 200
    
    data = response.json()
    assert data["query"] == "Python"
    assert len(data["documents"]) >= 2  # Should find at least 2 Python documents
    
    teardown_test_db()

def test_root_endpoint():
    """Test the root endpoint."""
    response = client.get("/")
    assert response.status_code == 200
    
    data = response.json()
    assert "message" in data
    assert data["message"] == "BM25 Search Service"

def test_health_check():
    """Test the health check endpoint."""
    response = client.get("/health")
    assert response.status_code == 200
    
    data = response.json()
    assert data["status"] == "healthy"

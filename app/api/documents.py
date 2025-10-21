import uuid
from typing import List, Optional

from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session

from app.database import get_db
from app.schemas import (
    DocumentCreate,
    DocumentResponse,
    DocumentSearchRequest,
    DocumentSearchResponse,
    DocumentUpdate,
    DocumentListResponse,
)
from app.services.document_service import DocumentService
from app.services.opensearch_service import OpenSearchService

router = APIRouter()


# Search endpoints must come BEFORE the {document_id} routes to avoid conflicts
@router.post("/documents/search", response_model=DocumentSearchResponse)
def search_documents(
    search_request: DocumentSearchRequest,
    db: Session = Depends(get_db)
):
    """Search documents using BM25."""
    document_service = DocumentService(db)
    opensearch_service = OpenSearchService()
    
    # Search in OpenSearch
    search_results = opensearch_service.search_documents(
        query=search_request.query,
        limit=search_request.limit,
        offset=search_request.offset
    )
    
    # Get document IDs from search results
    document_ids = [hit["_source"]["document_id"] for hit in search_results["hits"]]
    
    # Fetch full documents from database
    documents = []
    for doc_id in document_ids:
        document = document_service.get_document(uuid.UUID(doc_id))
        if document:
            documents.append(document)
    
    return DocumentSearchResponse(
        documents=documents,
        total=search_results["total"],
        query=search_request.query,
        limit=search_request.limit,
        offset=search_request.offset
    )


@router.get("/documents/search", response_model=DocumentSearchResponse)
def search_documents_get(
    query: str = Query(..., min_length=1, description="Search query"),
    limit: int = Query(10, ge=1, le=100, description="Maximum number of results"),
    offset: int = Query(0, ge=0, description="Number of results to skip"),
    db: Session = Depends(get_db)
):
    """Search documents using BM25 (GET endpoint)."""
    search_request = DocumentSearchRequest(
        query=query,
        limit=limit,
        offset=offset
    )
    return search_documents(search_request, db)


@router.post("/documents", response_model=DocumentResponse, status_code=201)
def create_document(
    document_data: DocumentCreate,
    db: Session = Depends(get_db)
):
    """Create a new document."""
    document_service = DocumentService(db)
    opensearch_service = OpenSearchService()
    
    # Create document in database
    document = document_service.create_document(
        title=document_data.title,
        metadata=document_data.metadata
    )
    
    # Index document in OpenSearch
    opensearch_service.index_document(document)
    
    return document


@router.get("/documents", response_model=DocumentListResponse)
def list_documents(
    limit: int = Query(10, ge=1, le=100, description="Maximum number of results"),
    offset: int = Query(0, ge=0, description="Number of results to skip"),
    db: Session = Depends(get_db)
):
    """List all documents with pagination."""
    document_service = DocumentService(db)
    documents, total = document_service.list_documents(limit=limit, offset=offset)
    
    return DocumentListResponse(
        documents=documents,
        total=total,
        limit=limit,
        offset=offset
    )


@router.get("/documents/{document_id}", response_model=DocumentResponse)
def get_document(
    document_id: uuid.UUID,
    db: Session = Depends(get_db)
):
    """Get a document by ID."""
    document_service = DocumentService(db)
    document = document_service.get_document(document_id)
    
    if not document:
        raise HTTPException(status_code=404, detail="Document not found")
    
    return document


@router.put("/documents/{document_id}", response_model=DocumentResponse)
def update_document(
    document_id: uuid.UUID,
    document_data: DocumentUpdate,
    db: Session = Depends(get_db)
):
    """Update a document."""
    document_service = DocumentService(db)
    opensearch_service = OpenSearchService()
    
    # Update document in database
    document = document_service.update_document(
        document_id=document_id,
        title=document_data.title,
        metadata=document_data.metadata
    )
    
    if not document:
        raise HTTPException(status_code=404, detail="Document not found")
    
    # Update document in OpenSearch
    opensearch_service.update_document(document)
    
    return document


@router.delete("/documents/{document_id}", status_code=204)
def delete_document(
    document_id: uuid.UUID,
    db: Session = Depends(get_db)
):
    """Delete a document."""
    document_service = DocumentService(db)
    opensearch_service = OpenSearchService()
    
    # Delete from database
    success = document_service.delete_document(document_id)
    if not success:
        raise HTTPException(status_code=404, detail="Document not found")
    
    # Delete from OpenSearch
    opensearch_service.delete_document(document_id)

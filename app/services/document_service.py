import uuid
from typing import List, Optional

from sqlalchemy.orm import Session
from sqlalchemy import func

from app.models import Document


class DocumentService:
    def __init__(self, db: Session):
        self.db = db
    
    def create_document(self, title: str, metadata: Optional[dict] = None) -> Document:
        """Create a new document."""
        document = Document(title=title, document_metadata=metadata)
        self.db.add(document)
        self.db.commit()
        self.db.refresh(document)
        return document
    
    def get_document(self, document_id: uuid.UUID) -> Optional[Document]:
        """Get a document by ID."""
        return self.db.query(Document).filter(Document.id == document_id).first()
    
    def update_document(self, document_id: uuid.UUID, title: Optional[str] = None, metadata: Optional[dict] = None) -> Optional[Document]:
        """Update a document."""
        document = self.get_document(document_id)
        if not document:
            return None
        
        if title is not None:
            document.title = title
        if metadata is not None:
            document.document_metadata = metadata
        
        self.db.commit()
        self.db.refresh(document)
        return document
    
    def delete_document(self, document_id: uuid.UUID) -> bool:
        """Delete a document."""
        document = self.get_document(document_id)
        if not document:
            return False
        
        self.db.delete(document)
        self.db.commit()
        return True
    
    def list_documents(self, limit: int = 10, offset: int = 0) -> tuple[List[Document], int]:
        """List documents with pagination."""
        total = self.db.query(func.count(Document.id)).scalar()
        documents = self.db.query(Document).offset(offset).limit(limit).all()
        return documents, total
    
    def search_documents_by_title(self, query: str, limit: int = 10, offset: int = 0) -> tuple[List[Document], int]:
        """Search documents by title using SQL LIKE (fallback when OpenSearch is not available)."""
        search_pattern = f"%{query}%"
        total = self.db.query(func.count(Document.id)).filter(Document.title.ilike(search_pattern)).scalar()
        documents = (
            self.db.query(Document)
            .filter(Document.title.ilike(search_pattern))
            .offset(offset)
            .limit(limit)
            .all()
        )
        return documents, total

import uuid
from datetime import datetime
from typing import Any, Dict, Optional

from pydantic import BaseModel, Field


class DocumentBase(BaseModel):
    title: str = Field(..., min_length=1, max_length=500, description="Document title")
    metadata: Optional[Dict[str, Any]] = Field(None, description="Additional metadata", alias="document_metadata")


class DocumentCreate(DocumentBase):
    pass


class DocumentUpdate(BaseModel):
    title: Optional[str] = Field(None, min_length=1, max_length=500, description="Document title")
    metadata: Optional[Dict[str, Any]] = Field(None, description="Additional metadata", alias="document_metadata")


class DocumentResponse(DocumentBase):
    id: uuid.UUID
    created_at: datetime
    updated_at: datetime

    class Config:
        from_attributes = True
        populate_by_name = True


class DocumentSearchRequest(BaseModel):
    query: str = Field(..., min_length=1, description="Search query")
    limit: int = Field(10, ge=1, le=100, description="Maximum number of results")
    offset: int = Field(0, ge=0, description="Number of results to skip")


class DocumentSearchResponse(BaseModel):
    documents: list[DocumentResponse]
    total: int
    query: str
    limit: int
    offset: int


class DocumentListResponse(BaseModel):
    documents: list[DocumentResponse]
    total: int
    limit: int
    offset: int

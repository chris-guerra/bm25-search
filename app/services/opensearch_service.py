import uuid
from typing import Any, Dict, List, Optional

from opensearchpy import OpenSearch
from opensearchpy.exceptions import NotFoundError

from app.config import settings
from app.models import Document
from app.opensearch_client import get_opensearch_client


class OpenSearchService:
    INDEX_NAME = "documents"
    
    def __init__(self):
        self.client = get_opensearch_client()
        self._ensure_index_exists()
    
    def _ensure_index_exists(self):
        """Create the index if it doesn't exist."""
        if not self.client.indices.exists(index=self.INDEX_NAME):
            self.client.indices.create(
                index=self.INDEX_NAME,
                body={
                    "settings": {
                        "number_of_shards": 1,
                        "number_of_replicas": 0,
                        "analysis": {
                            "analyzer": {
                                "default": {
                                    "type": "standard"
                                }
                            }
                        }
                    },
                    "mappings": {
                        "properties": {
                            "document_id": {
                                "type": "keyword"
                            },
                            "title": {
                                "type": "text",
                                "analyzer": "standard"
                            },
                            "created_at": {
                                "type": "date"
                            },
                            "updated_at": {
                                "type": "date"
                            },
                            "metadata": {
                                "type": "object"
                            }
                        }
                    }
                }
            )
    
    def index_document(self, document: Document) -> bool:
        """Index a document in OpenSearch."""
        try:
            doc_body = {
                "document_id": str(document.id),
                "title": document.title,
                "created_at": document.created_at.isoformat(),
                "updated_at": document.updated_at.isoformat(),
                "metadata": document.document_metadata or {}
            }
            
            self.client.index(
                index=self.INDEX_NAME,
                id=str(document.id),
                body=doc_body
            )
            return True
        except Exception as e:
            print(f"Error indexing document {document.id}: {e}")
            return False
    
    def update_document(self, document: Document) -> bool:
        """Update a document in OpenSearch."""
        try:
            doc_body = {
                "document_id": str(document.id),
                "title": document.title,
                "created_at": document.created_at.isoformat(),
                "updated_at": document.updated_at.isoformat(),
                "metadata": document.document_metadata or {}
            }
            
            self.client.index(
                index=self.INDEX_NAME,
                id=str(document.id),
                body=doc_body
            )
            return True
        except Exception as e:
            print(f"Error updating document {document.id}: {e}")
            return False
    
    def delete_document(self, document_id: uuid.UUID) -> bool:
        """Delete a document from OpenSearch."""
        try:
            self.client.delete(
                index=self.INDEX_NAME,
                id=str(document_id)
            )
            return True
        except NotFoundError:
            # Document doesn't exist in index, which is fine
            return True
        except Exception as e:
            print(f"Error deleting document {document_id}: {e}")
            return False
    
    def search_documents(self, query: str, limit: int = 10, offset: int = 0) -> Dict[str, Any]:
        """Search documents using BM25."""
        try:
            search_body = {
                "query": {
                    "multi_match": {
                        "query": query,
                        "fields": ["title^2", "metadata.*"],
                        "type": "best_fields",
                        "fuzziness": "AUTO"
                    }
                },
                "size": limit,
                "from": offset,
                "sort": [
                    "_score",
                    {"created_at": {"order": "desc"}}
                ]
            }
            
            response = self.client.search(
                index=self.INDEX_NAME,
                body=search_body
            )
            
            return {
                "hits": response["hits"]["hits"],
                "total": response["hits"]["total"]["value"],
                "max_score": response["hits"]["max_score"]
            }
        except Exception as e:
            print(f"Error searching documents: {e}")
            return {"hits": [], "total": 0, "max_score": 0.0}
    
    def get_document_by_id(self, document_id: uuid.UUID) -> Optional[Dict[str, Any]]:
        """Get a document from OpenSearch by ID."""
        try:
            response = self.client.get(
                index=self.INDEX_NAME,
                id=str(document_id)
            )
            return response["_source"]
        except NotFoundError:
            return None
        except Exception as e:
            print(f"Error getting document {document_id}: {e}")
            return None

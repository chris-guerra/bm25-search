import streamlit as st
import requests
import json
import uuid
from datetime import datetime
from typing import List, Dict, Optional
import pandas as pd

# Configuration
API_BASE_URL = "http://localhost:8000/api/v1"
DOCUMENTS_PER_PAGE = 10

# Initialize session state
if 'documents' not in st.session_state:
    st.session_state.documents = []
if 'current_page' not in st.session_state:
    st.session_state.current_page = 0
if 'search_query' not in st.session_state:
    st.session_state.search_query = ""
if 'is_searching' not in st.session_state:
    st.session_state.is_searching = False

def make_api_request(method: str, endpoint: str, data: Optional[Dict] = None) -> Optional[Dict]:
    """Make API request to the FastAPI backend."""
    try:
        url = f"{API_BASE_URL}{endpoint}"
        
        if method.upper() == "GET":
            response = requests.get(url)
        elif method.upper() == "POST":
            response = requests.post(url, json=data)
        elif method.upper() == "PUT":
            response = requests.put(url, json=data)
        elif method.upper() == "DELETE":
            response = requests.delete(url)
        else:
            st.error(f"Unsupported HTTP method: {method}")
            return None
            
        if response.status_code in [200, 201, 204]:
            return response.json() if response.content else {}
        else:
            st.error(f"API Error {response.status_code}: {response.text}")
            return None
            
    except requests.exceptions.ConnectionError:
        st.error("❌ Cannot connect to the API. Make sure the FastAPI backend is running on http://localhost:8000")
        return None
    except Exception as e:
        st.error(f"Error making API request: {str(e)}")
        return None

def load_documents():
    """Load all documents from the API."""
    result = make_api_request("GET", "/documents")
    if result:
        st.session_state.documents = result.get("documents", [])
        return True
    return False

def search_documents(query: str):
    """Search documents using the API."""
    if not query.strip():
        return load_documents()
    
    result = make_api_request("GET", f"/documents/search?query={query}")
    if result:
        st.session_state.documents = result.get("documents", [])
        return True
    return False

def create_document(title: str, metadata: Optional[Dict] = None):
    """Create a new document."""
    data = {"title": title}
    if metadata:
        data["metadata"] = metadata
    
    result = make_api_request("POST", "/documents", data)
    if result:
        return result
    return None

def update_document(document_id: str, title: str, metadata: Optional[Dict] = None):
    """Update an existing document."""
    data = {"title": title}
    if metadata:
        data["metadata"] = metadata
    
    result = make_api_request("PUT", f"/documents/{document_id}", data)
    if result:
        st.success(f"✅ Document updated successfully!")
        return True
    return False

def delete_document(document_id: str):
    """Delete a document."""
    result = make_api_request("DELETE", f"/documents/{document_id}")
    if result is not None:  # DELETE returns 204 (no content)
        st.success("✅ Document deleted successfully!")
        return True
    return False

def get_paginated_documents(documents: List[Dict], page: int, per_page: int = DOCUMENTS_PER_PAGE):
    """Get paginated documents."""
    start_idx = page * per_page
    end_idx = start_idx + per_page
    return documents[start_idx:end_idx]

def format_metadata(metadata: Optional[Dict]) -> str:
    """Format metadata for display."""
    if not metadata:
        return "No metadata"
    
    formatted_items = []
    for key, value in metadata.items():
        if isinstance(value, list):
            formatted_items.append(f"{key}: {', '.join(map(str, value))}")
        else:
            formatted_items.append(f"{key}: {value}")
    
    return " | ".join(formatted_items)

# Main UI
st.set_page_config(
    page_title="BM25 Search Service",
    page_icon="🔍",
    layout="wide"
)

st.title("🔍 BM25 Search Service")
st.markdown("---")

# Create tabs
tab1, tab2 = st.tabs(["📝 Add Documents", "🔍 Search & Manage Documents"])

# Tab 1: Add Documents
with tab1:
    st.subheader("📝 Add New Document")
    
    # Optional metadata section
    with st.expander("📋 Add Metadata (Optional)"):
        metadata_key = st.text_input("Key", placeholder="e.g., category", key="metadata_key")
        metadata_value = st.text_input("Value", placeholder="e.g., AI", key="metadata_value")
        add_metadata = st.button("Add Metadata Field", key="add_metadata_btn")
        
        if add_metadata and metadata_key and metadata_value:
            if 'new_metadata' not in st.session_state:
                st.session_state.new_metadata = {}
            st.session_state.new_metadata[metadata_key] = metadata_value
            st.success(f"Added: {metadata_key} = {metadata_value}")
            st.rerun()
        
        if 'new_metadata' in st.session_state and st.session_state.new_metadata:
            st.write("**Current metadata:**")
            for key, value in st.session_state.new_metadata.items():
                st.write(f"- {key}: {value}")
            
            if st.button("🗑️ Clear Metadata", key="clear_metadata_btn"):
                st.session_state.new_metadata = {}
                st.rerun()

    # Document creation form
    with st.form("add_document_form"):
        col1, col2 = st.columns([3, 1])
        
        with col1:
            new_title = st.text_input("Document Title", placeholder="Enter document title...")
        
        with col2:
            add_button = st.form_submit_button("➕ Add Document", use_container_width=True)
        
        if add_button and new_title:
            metadata = st.session_state.get('new_metadata', {})
            result = create_document(new_title, metadata if metadata else None)
            if result:
                st.success(f"✅ Document '{new_title}' created successfully!")
                
                # Display the API response details
                with st.expander("📋 Document Details", expanded=True):
                    st.write(f"**Document ID:** `{result['id']}`")
                    st.write(f"**Title:** {result['title']}")
                    st.write(f"**Created:** {result['created_at'][:19].replace('T', ' ')}")
                    st.write(f"**Updated:** {result['updated_at'][:19].replace('T', ' ')}")
                    
                    if result.get('document_metadata'):
                        st.write("**Metadata:**")
                        for key, value in result['document_metadata'].items():
                            st.write(f"- {key}: {value}")
                    else:
                        st.write("**Metadata:** None")
                
                # Clear metadata and form
                st.session_state.new_metadata = {}
                # Force a rerun to show the success message
                st.rerun()
            else:
                st.error("❌ Failed to create document. Please try again.")

# Tab 2: Search & Manage Documents
with tab2:
    # Search Section
    st.subheader("🔍 Search Documents")

    search_col1, search_col2 = st.columns([4, 1])

    with search_col1:
        search_query = st.text_input(
            "Search Query", 
            value=st.session_state.search_query,
            placeholder="Enter search terms...",
            key="search_input"
        )

    with search_col2:
        search_button = st.button("🔍 Search", use_container_width=True)

    # Handle search
    if search_button or search_query != st.session_state.search_query:
        st.session_state.search_query = search_query
        if search_query.strip():
            search_documents(search_query)
            st.session_state.is_searching = True
        else:
            load_documents()
            st.session_state.is_searching = False
        st.session_state.current_page = 0
        st.rerun()

    # Show search status
    if st.session_state.is_searching:
        st.info(f"🔍 Showing search results for: **{st.session_state.search_query}**")
    else:
        st.info("📄 Showing all documents")

    st.markdown("---")

    # Documents List Section
    st.subheader("📚 Documents")

    # Load documents if not already loaded
    if not st.session_state.documents:
        load_documents()

    if st.session_state.documents:
        # Pagination
        total_docs = len(st.session_state.documents)
        total_pages = (total_docs + DOCUMENTS_PER_PAGE - 1) // DOCUMENTS_PER_PAGE
        
        # Ensure current page is within bounds
        if st.session_state.current_page >= total_pages:
            st.session_state.current_page = max(0, total_pages - 1)
        
        if total_pages > 1:
            col1, col2, col3 = st.columns([1, 2, 1])
            
            with col1:
                if st.button("⬅️ Previous", disabled=st.session_state.current_page == 0, key="prev_page"):
                    st.session_state.current_page -= 1
                    st.rerun()
            
            with col2:
                st.write(f"Page {st.session_state.current_page + 1} of {total_pages} ({total_docs} documents)")
            
            with col3:
                if st.button("➡️ Next", disabled=st.session_state.current_page >= total_pages - 1, key="next_page"):
                    st.session_state.current_page += 1
                    st.rerun()
        
        # Display documents
        paginated_docs = get_paginated_documents(st.session_state.documents, st.session_state.current_page)
        
        for i, doc in enumerate(paginated_docs):
            with st.container():
                col1, col2, col3 = st.columns([6, 1, 1])
                
                with col1:
                    st.write(f"**{doc['title']}**")
                    st.write(f"📅 Created: {doc['created_at'][:10]}")
                    st.write(f"📝 Metadata: {format_metadata(doc.get('document_metadata'))}")
                
                with col2:
                    if st.button("✏️ Edit", key=f"edit_{doc['id']}"):
                        st.session_state[f"editing_{doc['id']}"] = True
                        st.rerun()
                
                with col3:
                    if st.button("🗑️ Delete", key=f"delete_{doc['id']}"):
                        if delete_document(doc['id']):
                            st.rerun()
                
                # Edit form (appears when edit button is clicked)
                if st.session_state.get(f"editing_{doc['id']}", False):
                    st.markdown("---")
                    st.write("**Edit Document:**")
                    
                    with st.form(f"edit_form_{doc['id']}"):
                        edit_title = st.text_input("Title", value=doc['title'], key=f"edit_title_{doc['id']}")
                        
                        # Edit metadata
                        current_metadata = doc.get('document_metadata', {})
                        if current_metadata:
                            st.write("**Current Metadata:**")
                            for key, value in current_metadata.items():
                                st.write(f"- {key}: {value}")
                        
                        col1, col2 = st.columns(2)
                        with col1:
                            save_button = st.form_submit_button("💾 Save Changes")
                        with col2:
                            cancel_button = st.form_submit_button("❌ Cancel")
                        
                        if save_button:
                            if update_document(doc['id'], edit_title, current_metadata):
                                st.session_state[f"editing_{doc['id']}"] = False
                                st.rerun()
                        
                        if cancel_button:
                            st.session_state[f"editing_{doc['id']}"] = False
                            st.rerun()
                    
                    st.markdown("---")
                
                if i < len(paginated_docs) - 1:
                    st.markdown("---")

    else:
        st.info("No documents found. Add a document in the 'Add Documents' tab to get started!")

# Footer
st.markdown("---")
st.markdown("**Backend API:** http://localhost:8000 | **API Docs:** http://localhost:8000/docs")

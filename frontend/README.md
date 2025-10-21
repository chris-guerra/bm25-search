# BM25 Search Frontend

A Streamlit frontend for the BM25 Search Service.

## Setup

1. Install dependencies:
```bash
pip install -r requirements.txt
```

2. Start the Streamlit app:
```bash
streamlit run app.py
```

## Features

- Search existing documents
- Add new documents
- Edit and delete documents
- Live updates
- Pagination (10 items per page)

## Configuration

The app connects to the FastAPI backend running on `http://localhost:8000`.
Make sure the backend is running before starting the frontend.

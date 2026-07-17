# Tri9T AI Engineering Internship Assignment

## Project Overview

This project implements a backend document intelligence system for the **CardioTrack CT-200 Home Blood Pressure Monitor Technical Manual**.

The system converts the document into a structured hierarchy and supports:

- Document hierarchy extraction
- Node retrieval
- Content hashing
- Document version comparison
- Staleness detection
- QA test case generation

---

## Tech Stack

- Python 3.11
- FastAPI
- Uvicorn
- SHA256 Hashing
- PyMuPDF
- Pydantic

---

## Project Structure

```
tri9t_assignment/
│
├── main.py
├── parser.py
├── database.py
├── models.py
├── README.md
├── approach.md
└── requirements.txt
```

---

## API Endpoints

### GET /

Returns service status.

Example Response:

```json
{
    "message": "Tri9T AI Assignment Running Successfully"
}
```

---

### GET /health

Returns API health status.

Example Response:

```json
{
    "status": "healthy",
    "project": "CT-200 Parser"
}
```

---

### GET /sections

Returns document hierarchy.

Example:

```json
[
    {
        "id": "2.1.1.1",
        "title": "Battery Life Under Typical Use",
        "level": 4
    }
]
```

---

### GET /node/{node_id}

Returns node information along with content hash.

Example:

```json
{
    "id": "2.1.1.1",
    "title": "Battery Life Under Typical Use",
    "content_hash": "a0ceac53..."
}
```

---

### GET /changes/{node_id}

Returns differences between document versions.

Example:

```json
{
    "node_id": "2.1.1.1",
    "changed": true,
    "old_value": "300 measurement cycles and battery warning below 15%",
    "new_value": "250 measurement cycles and battery warning below 10%"
}
```

---

### GET /stale/{node_id}

Checks whether generated test cases are stale.

Example:

```json
{
    "node_id": "2.1.1.1",
    "stale": true,
    "reason": "Generated test cases may no longer be valid because the source document changed."
}
```

---

### GET /testcases/{node_id}

Generates QA test cases for a node.

Example:

```json
{
    "node_id": "2.1.1.1",
    "generated_from_version": "v2"
}
```

---

## Installation

Install dependencies:

```bash
pip install -r requirements.txt
```

Run the application:

```bash
uvicorn main:app --reload
```

Open Swagger Documentation:

```
http://127.0.0.1:8000/docs
```

---

## Version Matching Strategy

The implementation compares document versions using:

- Section ID
- Content comparison
- SHA256 content hashes

Nodes with changed content are flagged as modified.

---

## Staleness Detection Strategy

Generated QA test cases maintain traceability to their source node.

When the source content changes between versions, generated outputs are marked as stale.

---

## Known Limitations

- Current implementation uses in-memory storage.
- Real OCR extraction is not implemented.
- SQLite persistence is not implemented.
- Semantic matching between versions is not implemented.
- Image-only PDFs are not currently supported.

---

## Future Improvements

- SQLite integration
- MongoDB support
- Real PDF parsing pipeline
- OCR support
- LLM integration using Gemini or OpenAI
- Semantic version matching

---

## Author

Submitted for the **Tri9T AI Engineering Internship Assignment**.
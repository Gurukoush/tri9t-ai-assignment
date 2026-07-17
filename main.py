from fastapi import FastAPI
from parser import (
    get_sections,
    get_node,
    check_changes,
    check_staleness,
    generate_test_cases
)

app = FastAPI(
    title="Tri9T AI Assignment",
    description="CT-200 Document Intelligence API",
    version="1.0"
)

@app.get("/")
def home():
    return {
        "message": "Tri9T AI Assignment Running Successfully"
    }


@app.get("/health")
def health():
    return {
        "status": "healthy",
        "project": "CT-200 Parser"
    }


@app.get("/sections")
def sections():
    return get_sections()


@app.get("/node/{node_id}")
def node(node_id: str):
    return get_node(node_id)


@app.get("/changes/{node_id}")
def changes(node_id: str):
    return check_changes(node_id)


@app.get("/stale/{node_id}")
def stale(node_id: str):
    return check_staleness(node_id)


@app.get("/testcases/{node_id}")
def testcases(node_id: str):
    return generate_test_cases(node_id)
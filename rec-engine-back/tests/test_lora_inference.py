import pytest
from fastapi.testclient import TestClient
from lora_inference.app_lora import app
from uuid import uuid4

client = TestClient(app)

def test_lora_infer():
    payload = {"text": "Test rapide", "clone_id": str(uuid4())}
    resp = client.post("/lora/infer", json=payload)
    assert resp.status_code == 200
    data = resp.json()
    assert data["clone_id"] == payload["clone_id"]
    assert isinstance(data["embeddings"], list)
    assert len(data["embeddings"]) > 0

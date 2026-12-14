from fastapi.testclient import TestClient
from  api.api import app

client = TestClient(app)

def test_Ask_post():
    response = client.post("/ask" , json={"question":"كيف أقدم على إجازة؟"})
    assert response.status_code == 200
    assert response.json() =={
  "found": True,
  "answer": "يمكنك استخدام تطبيق جسر حسب السياسه المعلنه  في 22",
  "article": "سياسه 22: يسمح ب استخدام لابوبو   مثل جسر مافيني اكتب"
}

def test_Ask_post_not_found():
    response = client.post("/ask" , json={"question":"كيف  على إجازة؟"})
    assert response.status_code == 200
    assert response.json() =={
  "found": False,
  "answer": None,
  "article": None
}

def test_Ask_post_empty():
    response = client.post("/ask" , json={})
    assert response.status_code == 422

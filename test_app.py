from app import app

def test_health():
    r = app.test_client().get("/health")
    assert r.status_code == 200

def test_add_and_list():
    c = app.test_client()
    r = c.post("/tasks", json={"title": "learn devops"})
    assert r.status_code == 201
    r = c.get("/tasks")
    assert any(t["title"] == "learn devops" for t in r.get_json())
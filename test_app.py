from app import app, todos


def _client():
    app.config["TESTING"] = True
    return app.test_client()


def setup_function():
    todos.clear()


def test_index():
    resp = _client().get("/")
    assert resp.status_code == 200
    assert resp.json["status"] == "ok"


def test_get_todos_empty():
    resp = _client().get("/todos")
    assert resp.status_code == 200
    assert resp.json == []


def test_create_todo():
    client = _client()
    resp = client.post("/todos", json={"title": "Buy milk"})
    assert resp.status_code == 201
    assert resp.json["title"] == "Buy milk"
    assert resp.json["done"] is False
    assert "id" in resp.json


def test_get_todos_after_create():
    client = _client()
    client.post("/todos", json={"title": "Task 1"})
    resp = client.get("/todos")
    assert len(resp.json) == 1


def test_delete_todo():
    client = _client()
    create_resp = client.post("/todos", json={"title": "To delete"})
    todo_id = create_resp.json["id"]
    resp = client.delete(f"/todos/{todo_id}")
    assert resp.status_code == 200
    assert resp.json["deleted"] == todo_id


def test_delete_not_found():
    resp = _client().delete("/todos/999")
    assert resp.status_code == 404

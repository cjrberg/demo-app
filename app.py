"""Simple Flask app — a todo API."""

from flask import Flask, jsonify, request

app = Flask(__name__)

todos: list[dict] = []
_next_id = 1


@app.get("/")
def index():
    return jsonify({"status": "ok"})


@app.get("/todos")
def get_todos():
    return jsonify(todos)


@app.post("/todos")
def create_todo():
    global _next_id
    data = request.get_json()
    todo = {
        "id": _next_id,
        "title": data.get("title", ""),
        "done": data.get("done", False),
    }
    _next_id += 1
    todos.append(todo)
    return jsonify(todo), 201


@app.delete("/todos/<int:todo_id>")
def delete_todo(todo_id: int):
    global todos
    before = len(todos)
    todos = [t for t in todos if t["id"] != todo_id]
    if len(todos) == before:
        return jsonify({"error": "not found"}), 404
    return jsonify({"deleted": todo_id})


if __name__ == "__main__":
    app.run(debug=True)

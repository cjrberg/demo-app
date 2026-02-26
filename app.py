"""Simple Flask app — a todo API."""

from flask import Flask, jsonify

app = Flask(__name__)

todos: list[dict] = []


@app.get("/")
def index():
    return jsonify({"status": "ok"})


if __name__ == "__main__":
    app.run(debug=True)
